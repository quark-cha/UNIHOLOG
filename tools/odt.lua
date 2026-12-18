-- fix-images.lua
function Image(img)
  img.attributes['width'] = '100%'
  img.attributes['height'] = 'auto'
  return img
end