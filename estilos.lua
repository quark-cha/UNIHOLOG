-- ============================================================
-- estilos.lua (corregido para pandoc 3.x)
-- 1. Aplica estilos a encabezados
-- 2. Lee .bib y genera bibliografía
-- 3. Ajusta imágenes y tablas
-- ============================================================

function extraer_valor(linea, campo)
    local patron = campo .. "%s*=%s*{([^}]+)}"
    local valor = linea:match(patron)
    return valor
end

function limpiar(texto)
    if texto then
        texto = texto:gsub("^{", ""):gsub("}$", "")
        texto = texto:gsub("^%s+", ""):gsub("%s+$", "")
    end
    return texto
end

function Header(el)
    if el.level == 1 then
        el.attributes.style = "Título 1"
    elseif el.level == 2 then
        el.attributes.style = "Título 2"
    elseif el.level == 3 then
        el.attributes.style = "Título 3"
    end
    return el
end

function Image(el)
    el.attributes.width = "100%"
    el.attributes.height = "auto"
    return el
end

function Table(t)
    -- Usar attributes o attr según disponibilidad
    local attrs = t.attributes or t.attr
    if attrs then
        local current = attrs.style or ""
        if not current:find("width") then
            attrs.style = current .. " width:100%;"
        end
    end
    return t
end

function Pandoc(doc)
    local bib_file = doc.meta['bibliography']
    if not bib_file then return doc end

    local f = io.open(tostring(bib_file), "r")
    if not f then return doc end
    local content = f:read("*all")
    f:close()

    local referencias = {}
    local current = {}
    local dentro = false

    for line in content:gmatch("[^\r\n]+") do
        line = line:gsub("^%s+", ""):gsub("%s+$", "")
        if line:match("^@") then
            if dentro and current.author and current.title then
                table.insert(referencias, current)
            end
            current = {}
            dentro = true
        elseif dentro then
            if line:match("^author%s*=") then
                current.author = extraer_valor(line, "author")
            elseif line:match("^title%s*=") then
                current.title = extraer_valor(line, "title")
            elseif line:match("^year%s*=") then
                current.year = extraer_valor(line, "year")
            elseif line:match("^journal%s*=") then
                current.journal = extraer_valor(line, "journal")
            elseif line:match("^doi%s*=") then
                current.doi = extraer_valor(line, "doi")
            elseif line:match("^url%s*=") then
                current.url = extraer_valor(line, "url")
            elseif line:match("^}") then
                if current.author and current.title then
                    table.insert(referencias, current)
                end
                current = {}
                dentro = false
            end
        end
    end

    table.sort(referencias, function(a, b)
        return (limpiar(a.author or "") < limpiar(b.author or ""))
    end)

    local lines = {}
    for _, ref in ipairs(referencias) do
        local linea = ""
        if ref.author then
            local autor = limpiar(ref.author):gsub(" and ", ", ")
            linea = autor
        else
            linea = "Anónimo"
        end
        if ref.year then
            linea = linea .. " (" .. limpiar(ref.year) .. ")."
        else
            linea = linea .. " (s.f.)."
        end
        if ref.title then
            linea = linea .. " " .. limpiar(ref.title) .. "."
        end
        if ref.journal then
            linea = linea .. " " .. limpiar(ref.journal) .. "."
        end
        if ref.doi then
            linea = linea .. " https://doi.org/" .. limpiar(ref.doi)
        elseif ref.url then
            linea = linea .. " " .. limpiar(ref.url)
        end
        table.insert(lines, linea)
    end

    if #lines > 0 then
        local bib_div = pandoc.Div({}, {class = "bibliografia"})
        table.insert(bib_div.content, pandoc.Header(1, "Bibliografía"))
        for _, line in ipairs(lines) do
            table.insert(bib_div.content, pandoc.Para(pandoc.Str(line)))
        end
        table.insert(doc.blocks, bib_div)
    end

    return doc
end