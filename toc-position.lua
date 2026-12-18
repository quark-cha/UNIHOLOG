-- toc-insert.lua
-- Reemplaza <!-- insert-toc-here --> por una tabla de contenidos generada a partir de los encabezados.

local headers = {}

function Header(el)
  table.insert(headers, {level = el.level, text = pandoc.utils.stringify(el.content)})
  return nil
end

function RawBlock(el)
  if el.text == "<!-- insert-toc-here -->" then
    if #headers == 0 then
      return nil
    end
    local toc = {}
    table.insert(toc, '<div class="toc">')
    local current_level = 1
    for _, h in ipairs(headers) do
      local lvl = h.level
      if lvl > current_level then
        for i = current_level+1, lvl do
          table.insert(toc, '<ul>')
        end
      elseif lvl < current_level then
        for i = lvl+1, current_level do
          table.insert(toc, '</ul>')
        end
      end
      local id = h.text:gsub('%s+', '-'):gsub('[^%w-]', ''):lower()
      table.insert(toc, '<li><a href="#'..id..'">'..h.text..'</a></li>')
      current_level = lvl
    end
    for i = 2, current_level do
      table.insert(toc, '</ul>')
    end
    table.insert(toc, '</div>')
    return pandoc.RawBlock('html', table.concat(toc, '\n'))
  end
  return nil
end