-- Pick one volume's text out of manuscript/back-covers.md for cover.latex.
-- Sets `headline`, `blurb` and `series-blurb`; stops the build if any of them is missing.
function Pandoc(doc)
  local id = pandoc.utils.stringify(doc.meta['volume-id'])
  local sections, current = {}, nil
  for _, block in ipairs(doc.blocks) do
    if block.t == 'Header' then
      current = pandoc.utils.stringify(block)
      sections[current] = pandoc.Blocks {}
    elseif current and block.t ~= 'RawBlock' then
      sections[current]:insert(block)
    end
  end
  local text, series = sections['Volume ' .. id], sections['Series']
  assert(text and #text > 1, 'back-covers.md: no text for Volume ' .. id)
  assert(series and #series > 0, 'back-covers.md: no Series paragraph')
  doc.meta.headline = pandoc.utils.stringify(text:remove(1))
  doc.meta.blurb = pandoc.MetaBlocks(text)
  doc.meta['series-blurb'] = pandoc.MetaBlocks(series)
  return doc
end
