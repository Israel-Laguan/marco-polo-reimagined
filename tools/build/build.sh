#!/usr/bin/env bash
# Run from any working directory. All generated files go to build/ by default.
set -euo pipefail
cd "$(dirname "$0")/../.."

if [[ ${1:-} == media ]]; then
    py=tools/media/.venv/bin/python
    if [[ ! -x $py ]]; then
        python3 -m venv tools/media/.venv
        "$py" -m pip install -q -r tools/media/requirements.txt
    fi
    "$py" tools/media/map.py --test
    "$py" tools/media/map.py
    python3 tools/media/timeline.py --test
    python3 tools/media/timeline.py
    exit
fi
if [[ $# == 0 ]]; then
    set -- sample manuscript/vol-2/ch-02-person-palace.md manuscript/vol-2/ch-05-ahmad-paper-coal.md \
        manuscript/vol-1/front-02-maps-outbound.md tools/build/samples/conventions.md
fi

format=latex
case "$1" in
    html|epub|txt|cover|endpapers) format=$1; shift ;;
esac
name=${1:-}
if [[ ! $name =~ ^[[:alnum:]][[:alnum:]_-]*$ ]]; then
    echo "Usage: $0 [html|epub|txt|cover|endpapers] vol1|vol2|... or $0 NAME FILE.md..." >&2
    exit 2
fi
shift
volume=
case "$name" in
    vol[1-9]|vol[1-9][0-9])
        [[ $# == 0 ]] || { echo "A volume takes its reading order from manuscript/edition.json" >&2; exit 2; }
        volume="manuscript/vol-${name#vol}"
        arguments=$(python3 tools/edition.py arguments "$name")
        mapfile -t files <<< "$arguments"
        ;;
    *)
        [[ $format == latex && $# -gt 0 ]] || { echo "Specify a volume or a list of Markdown files" >&2; exit 2; }
        files=()
        for file in "$@"; do
            case "$file" in
                vol-[1-9]/*|vol-[1-9][0-9]/*) file="manuscript/$file" ;;
            esac
            files+=("$file")
        done
        ;;
esac

out=${BOOK_OUTPUT_DIR:-build}
mkdir -p "$out"
if [[ $format == endpapers ]]; then
    python3 tools/build/endpapers.py "$name" "$out/$name-endpapers.pdf"
    echo "$out/$name-endpapers.pdf"
    exit
fi
if [[ -n $volume && $format != cover ]]; then
    python3 tools/build/credits.py "$name" > "$out/$name-credits.md"
    files+=("$out/$name-credits.md")
fi

cover_arguments=
if [[ $format == cover || $format == epub ]]; then
    cover_arguments=$(python3 tools/edition.py cover "$name") # empty when the volume has no cover
fi

# build_cover NAME PAGES: the full wrap for a book of PAGES pages.
build_cover() {
    local target=$1 pages=$2 arguments=$cover_arguments
    mapfile -t arguments <<< "$arguments"
    pandoc -f markdown "${arguments[@]}" -M "pages=$pages" -t latex \
        --template tools/build/cover.latex --lua-filter tools/build/cover.lua -o "$out/$target.tex"
    latexmk -lualatex -interaction=nonstopmode -halt-on-error -recorder -outdir="$out" "$out/$target.tex" \
        >"$out/$target.build.log" 2>&1 || { tail -60 "$out/$target.build.log" >&2; return 1; }
    if grep -E 'Missing character|Overfull' "$out/$target.log"; then
        echo "$out/$target: missing glyphs or text that does not fit" >&2
        return 1
    fi
}
if [[ $format == cover ]]; then
    [[ -n $cover_arguments ]] || { echo "$name has no cover in manuscript/edition.json" >&2; exit 1; }
    [[ -f $out/$name.pdf ]] || { echo "Build $name first: the spine width depends on its page count" >&2; exit 1; }
    build_cover "$name-cover" "$(pdfinfo "$out/$name.pdf" | awk '/^Pages:/ {print $2}')"
    echo "$out/$name-cover.pdf"
    exit
fi

common=(-f markdown-subscript-superscript --lua-filter tools/build/map-links.lua
        --bibliography manuscript/bibliography.bib)
if [[ $format != latex ]]; then
    options=(-s --toc --resource-path="$volume" --lua-filter tools/build/preview.lua
             -M 'reference-section-title=Works cited')
    if [[ $format == html ]]; then
        BOOK_HTML_ASSETS=$(python3 -c 'import os, sys; print(os.path.relpath("manuscript/assets", sys.argv[1]))' "$out")
        export BOOK_HTML_ASSETS
        options+=(--include-in-header tools/build/parallel-text.html)
    fi
    if [[ $format == epub ]]; then
        # Small JPEG copies of the raster masters; their directory goes first on the resource path.
        python3 tools/build/epub_images.py "$out/epub-assets" $(printf '%s\n' "${files[@]}" | grep '\.md$')
        options+=(--resource-path="$out/epub-assets/$(basename "$volume")" --css tools/build/epub.css --toc-depth=2
                 --lua-filter tools/build/epub.lua)
        if [[ -n $cover_arguments ]]; then
            # The covers are the two 6 x 9 in panels of a wrap whose spine is 0.5 in (200 pages).
            build_cover "$name-epub-cover" 200
            pdftoppm -r 200 -x 1325 -y 25 -W 1200 -H 1800 -jpeg -singlefile "$out/$name-epub-cover.pdf" "$out/$name-front"
            pdftoppm -r 200 -x 25 -y 25 -W 1200 -H 1800 -jpeg -singlefile "$out/$name-epub-cover.pdf" \
                "$out/epub-assets/$(basename "$volume")/back-cover"
            options+=(--epub-cover-image="$out/$name-front.jpg"
                     -M "back-cover-text=$(pdftotext -x 9 -y 9 -W 432 -H 648 "$out/$name-epub-cover.pdf" - | tr -s '\n\f' ' ')")
        fi
        # Same dates on every build: a rebuild is byte-identical.
        export SOURCE_DATE_EPOCH=${SOURCE_DATE_EPOCH:-$(git log -1 --format=%ct 2>/dev/null || echo 315532800)}
    fi
    writer=$format
    if [[ $format == txt ]]; then
        writer=plain
        options+=(--wrap=none)
    fi
    pandoc "${files[@]}" "${common[@]}" "${options[@]}" -t "$writer" -o "$out/$name.$format" \
        2>"$out/$name.$format.log" || { cat "$out/$name.$format.log" >&2; exit 1; }
    if grep -Ei 'citeproc|not found' "$out/$name.$format.log"; then
        echo "$out/$name.$format: unresolved resource or citation" >&2
        exit 1
    fi
    echo "$out/$name.$format"
    exit
fi

pandoc "${files[@]}" "${common[@]}" -t latex --template tools/build/book.latex \
    --lua-filter tools/build/book.lua --top-level-division=chapter --biblatex \
    -o "$out/$name.tex" 2>"$out/$name.pandoc.log" || { cat "$out/$name.pandoc.log" >&2; exit 1; }
if [[ ${BOOK_TEX_ONLY:-0} == 1 ]]; then
    echo "$out/$name.tex"
    exit 0
fi
latexmk -lualatex -interaction=nonstopmode -halt-on-error -recorder -outdir="$out" "$out/$name.tex" \
    >"$out/$name.build.log" 2>&1 || { tail -60 "$out/$name.build.log" >&2; exit 1; }

echo "$(grep -c 'placeholder for' "$out/$name.pandoc.log" || true) placeholders," \
    "$(grep -c 'px wide' "$out/$name.pandoc.log" || true) undersized rasters," \
    "$(grep -cE 'Overfull .*hbox [(][0-9]{2,}' "$out/$name.log" || true) overfull lines (>= 10pt)," \
    "$(grep -o '[0-9]* pages' "$out/$name.log" | tail -1)"
grep 'book.lua:' "$out/$name.pandoc.log" || true
if grep -E 'Missing character|Citation .+undefined|Reference .+undefined|There were undefined (references|citations)|could not be found in the database' "$out/$name.log"; then
    echo "$out/$name: unresolved citations, references, or glyphs" >&2
    exit 1
fi
if [[ ${BOOK_STRICT:-0} == 1 ]] && grep -E 'placeholder for|px wide' "$out/$name.pandoc.log"; then
    echo "$out/$name: unusable print assets" >&2
    exit 1
fi
if [[ $name == sample ]]; then
    for macro in bookchapter chaptertag 'begin{epigraphq}' 'begin{aside}' 'begin{howto}' \
        scenebreak notemark noteitem 'mk{' figplaceholder includegraphics 'begin{longtable}' autocite; do
        grep -Fq "$macro" "$out/$name.tex" || { echo "Sample check failed for $macro" >&2; exit 1; }
    done
fi
echo "$out/$name.pdf"
