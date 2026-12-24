-- preview.lua: HTML / EPUB citations like the print build (BLD.T9). Runs citeproc itself:
-- use it instead of --citeproc, with --bibliography and --csl as usual.
-- Pandoc's biblatex reader drops `shorthand`, so no CSL can print "YC": the sigla are read from
-- the `shorthand` fields of the bibliography, and cites of them are written here as "YC 1.61" /
-- "YC Add. on 2.23" inside the same parentheses as any other key in the group, the keys go to
-- nocite (Works cited still lists them), and the Abbreviations page (manuscript/abbreviations.md,
-- as in book.latex) goes first. Their Works cited entries lead with the siglum,
-- "YC (Polo, Marco, and Rustichello da Pisa). 1903. …", as biblatex prints them.
local SIGLA = {} -- citation key -> siglum
local stringify = pandoc.utils.stringify
local used = {}
local volume_id

local function siglum(c)
  local pre, loc = stringify(c.prefix), stringify(c.suffix):gsub('^,?%s*', '')
  return (pre ~= '' and pre .. ' ' or '') .. SIGLA[c.id] .. (loc ~= '' and ' ' .. loc or '')
end

local function Cite(el)
  local pieces, real = {}, {} -- pieces: siglum strings and Citations, in source order
  for _, c in ipairs(el.citations) do
    if SIGLA[c.id] then used[c.id] = true; table.insert(pieces, siglum(c))
    else table.insert(pieces, c); table.insert(real, c) end
  end
  if #real == #el.citations then return nil end
  if #real == 0 then
    local t = {}
    for _, p in ipairs(pieces) do t[#t + 1] = p end
    return pandoc.Inlines('(' .. table.concat(t, '; ') .. ')')
  end
  -- mixed group: a siglum joins the prefix of the next real citation, or the suffix of the last
  local before = {}
  for _, p in ipairs(pieces) do
    if type(p) == 'string' then table.insert(before, p)
    elseif #before > 0 then
      p.prefix = pandoc.Inlines(table.concat(before, '; ') .. ';') .. (#p.prefix > 0 and pandoc.Inlines(' ') .. p.prefix or {})
      before = {}
    end
  end
  if #before > 0 then
    local last = real[#real]
    last.suffix = last.suffix .. pandoc.Inlines('; ' .. table.concat(before, '; '))
  end
  el.citations = real
  return el
end

-- "Cordier, Henri. 1920." -> "YC Add. (Cordier, Henri). 1920."
local function lead(div)
  local id = div.identifier:match('^ref%-(.+)$')
  local para = SIGLA[id] and div.content[1]
  if not (para and para.content) then return nil end
  for k, el in ipairs(para.content) do
    if el.t == 'Str' and el.text:match('%.$') then
      para.content[k] = pandoc.Str(el.text:sub(1, -2) .. ').')
      para.content:insert(1, pandoc.Str(SIGLA[id] .. ' ('))
      return div
    end
  end
end

local function Pandoc(doc)
  -- As in print, show the glossary title as the sole heading for B2.
  for i = #doc.blocks - 1, 1, -1 do
    local label, title = doc.blocks[i], doc.blocks[i + 1]
    if label.t == 'Header' and label.level == 1 and stringify(label):match('^Back Matter [IVX]+%-2$')
        and title.t == 'Header' and title.level == 2 and title.identifier == 'names-and-pronunciation' then
      title.level = 1
      doc.blocks:remove(i)
    end
  end

  local keys = {}
  for id in pairs(used) do table.insert(keys, id) end
  if #keys == 0 then return pandoc.utils.citeproc(doc) end
  table.sort(keys)
  local nocite = doc.meta.nocite and pandoc.Inlines(doc.meta.nocite) or pandoc.Inlines({})
  for _, id in ipairs(keys) do
    nocite:insert(pandoc.Cite({}, { pandoc.Citation(id, 'NormalCitation') }))
  end
  doc.meta.nocite = nocite
  local f = assert(io.open('manuscript/abbreviations.md'))
  local abbr = pandoc.read(f:read('a'), 'markdown').blocks
  f:close()
  abbr:extend(doc.blocks)
  doc.blocks = abbr
  return pandoc.utils.citeproc(doc):walk({ Div = lead })
end

local function Span(span)
  -- The manuscript's comparative quotation source is for tools/local/comparanda.py.
  -- A literal src attribute on an HTML span is invalid in the EPUB output.
  if span.attributes.src then
    span.attributes.src = nil
    return span
  end
end

local function Image(img)
  -- EPUB: epub_images.py writes JPEG copies of the raster masters (same name, .jpg)
  if FORMAT:match('^epub') then
    img.src = img.src:gsub('(%.%./assets/.*)%.png$', '%1.jpg')
    -- the figure keeps the full caption; the alt text is its first sentence
    local alt = stringify(img.caption)
    img.caption = pandoc.Inlines(alt:match('^(.-[%.%?!])%s') or alt)
    return img
  end
  local assets = os.getenv('BOOK_HTML_ASSETS')
  if FORMAT ~= 'html' or not assets then return nil end
  local src, matches = img.src:gsub('^%.%./assets/', function() return assets .. '/' end)
  if matches == 0 then return nil end
  img.src = src
  return img
end

local plate = 0
local function Figure(fig)
  -- Number the plates of a volume as print does; the image credits refer to these numbers.
  local caption = fig.caption.long[1]
  if volume_id and caption and caption.content then
    plate = plate + 1
    caption.content:insert(1, pandoc.Str(('Plate %s.%d: '):format(volume_id, plate)))
  end
  if not FORMAT:match('^epub') or fig.identifier == '' then return fig end
  -- The EPUB writer resolves links across chapters for Div IDs, but misses Figure IDs.
  local id = fig.identifier
  fig.identifier = ''
  return pandoc.Div({ fig }, pandoc.Attr(id))
end

local function Meta(meta)
  volume_id = meta['volume-id'] and stringify(meta['volume-id'])
  if not meta.bibliography then return end
  local key
  for line in io.lines(stringify(meta.bibliography)) do
    key = line:match('^@%w+{([^,%s]+),') or key
    local siglum = line:match('^%s*shorthand%s*=%s*{(.-)},?%s*$')
    if siglum then SIGLA[key] = siglum end
  end
end

return { { Meta = Meta }, { Cite = Cite, Span = Span, Image = Image, Figure = Figure }, { Pandoc = Pandoc } }
