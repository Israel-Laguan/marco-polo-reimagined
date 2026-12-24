-- epub.lua: popup Notes for EPUB readers. Run after preview.lua (EPUB only).
-- Body `[n]` -> superscript noteref link; each `[n] ...` paragraph under `## Notes` -> an
-- <aside epub:type="footnote"> whose number links back. IDs carry the chapter count, so they
-- stay unique across a volume. Mirrors book.lua: same Notes detection, `~` printed as U+223C,
-- and the how-to box (`::: howto`) keeps its example [3] unlinked.
local stringify = pandoc.utils.stringify
local function is_notes(b) return b.t == 'Header' and stringify(b) == 'Notes' end
local function raw(s) return pandoc.RawBlock('html', s) end

local chap, in_notes = 0, false
local refs, notes = {}, {} -- "chapter:n" -> true, to report a number without its Note

local function id(n) return string.format('c%02d-n%s', chap, n) end

local function link_refs(inls)
  local out = pandoc.Inlines({})
  for _, el in ipairs(inls) do
    local n, rest = nil, nil
    if el.t == 'Str' then n, rest = el.text:match('^%[(%d+)%](.*)$') end
    if n then
      if #out > 0 and out[#out].t == 'Space' then out:remove(#out) end -- as in print: no space before the mark
      refs[chap .. ':' .. n] = true
      out:insert(pandoc.Link({ pandoc.Superscript({ pandoc.Str(n) }) }, '#' .. id(n), '',
        pandoc.Attr('r-' .. id(n), {}, { { 'epub:type', 'noteref' } })))
      if rest ~= '' then out:insert(pandoc.Str(rest)) end
    else
      out:insert(el)
    end
  end
  return out
end

-- Links into the repository (../assets/ATTRIBUTIONS.md, other .md files) lead nowhere in a book.
local function dead_link(l)
  if l.target:match('^%.%./') or l.target:match('%.md') then return l.content end
end

local function note(para)
  local first = para.content[1]
  local n = first and first.t == 'Str' and first.text:match('^%[(%d+)%]$')
  if not n then return { para } end
  notes[chap .. ':' .. n] = true
  local c = para.content:clone()
  c:remove(1)
  if c[1] and c[1].t == 'Space' then c:remove(1) end
  if c[1] and c[1].t == 'Str' and c[1].text == '~' then c[1] = pandoc.Str('∼') end
  c = pandoc.Inlines(c):walk({ Link = dead_link })
  c:insert(1, pandoc.Space())
  c:insert(1, pandoc.Link({ pandoc.Str(n .. '.') }, '#r-' .. id(n))) -- tap the number to go back
  return {
    raw('<aside epub:type="footnote" id="' .. id(n) .. '">'),
    pandoc.Para(c),
    raw('</aside>'),
  }
end

function Pandoc(doc)
  local out = pandoc.List()
  for _, b in ipairs(doc.blocks) do
    if b.t == 'Header' and b.level == 1 then chap = chap + 1; in_notes = false end
    if is_notes(b) then
      in_notes = true
      out:insert(b)
    elseif b.t == 'Header' then
      in_notes = false
      out:insert(b)
    elseif in_notes and b.t == 'Para' then
      out:extend(note(b))
    elseif b.t == 'Div' and b.classes:includes('howto') then
      out:insert(b)
    else
      out:insert(b:walk({ Inlines = link_refs, Link = dead_link }))
    end
  end
  for k in pairs(refs) do
    if not notes[k] then io.stderr:write('epub.lua: chapter ' .. k:gsub(':', ' has a citation [') .. '] with no Note\n') end
  end
  if doc.meta['back-cover-text'] then -- set by build.sh; the alt text carries the words in the picture
    out:insert(pandoc.Div({ pandoc.Para({ pandoc.Image(
      'Back cover. ' .. stringify(doc.meta['back-cover-text']), 'back-cover.jpg') }) }, pandoc.Attr('', { 'back-cover' })))
  end
  doc.blocks = out
  return doc
end
