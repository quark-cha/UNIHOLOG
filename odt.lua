function Image(el)
  local ancho = PANDOC_STATE.page_width  -- ancho real de la página
  if ancho then
    el.attributes["width"] = tostring(ancho) .. "pt"
  end
  return el
end
