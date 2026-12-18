-- Removes author notes such as `(XXX, add more background)` before rendering.
-- A note starts with "(XXX" and ends at the matching closing parenthesis in the same paragraph.

local function is_gap(el)
  return el.t == "Space" or el.t == "SoftBreak"
end

-- Position of the ")" that closes the note, counting nested parentheses.
local function find_close(text, from, depth)
  for pos = from, #text do
    local char = text:sub(pos, pos)
    if char == "(" then depth = depth + 1 end
    if char == ")" then depth = depth - 1 end
    if depth == 0 then return pos, depth end
  end
  return nil, depth
end

-- Finds the end of a note: the index of its last element and the text after the ")".
local function note_end(inlines, first, start)
  local depth = 0
  for i = first, #inlines do
    if inlines[i].t == "Str" then
      local close
      close, depth = find_close(inlines[i].text, i == first and start or 1, depth)
      if close then return i, inlines[i].text:sub(close + 1) end
    end
  end
end

local function strip(inlines)
  local out, i, changed = pandoc.Inlines({}), 1, false
  while i <= #inlines do
    local el = inlines[i]
    local start = el.t == "Str" and el.text:find("%(XXX%f[^%w]")
    local last, rest
    if start then
      last, rest = note_end(inlines, i, start)
      if not last then
        quarto.log.warning("notes.lua: no closing parenthesis for the note " .. pandoc.utils.stringify(inlines))
      end
    end
    if last then
      changed = true
      local before = el.text:sub(1, start - 1)
      if before ~= "" then out:insert(pandoc.Str(before)) end
      -- Avoid a space before punctuation and double spaces.
      if before == "" and #out > 0 and is_gap(out[#out]) and not rest:match("^[%w(]") then out:remove() end
      if rest ~= "" then
        inlines[last] = pandoc.Str(rest) -- may start another note
        i = last
      else
        i = last + 1
        if #out == 0 and inlines[i] and is_gap(inlines[i]) then i = i + 1 end
      end
    else
      out:insert(el)
      i = i + 1
    end
  end
  if changed then return out end
end

-- List items that contained only a note.
local function drop_empty_items(list)
  list.content = list.content:filter(function(item)
    return not (#item == 0 or (#item == 1 and item[1].t == "Plain" and #item[1].content == 0))
  end)
  if #list.content == 0 then return {} end
  return list
end

-- Box titles are plain-text attributes.
local function strip_title(el)
  local title = el.attributes["title"]
  if not title or not title:find("(XXX", 1, true) then return nil end
  el.attributes["title"] = title:gsub("%s*(%b())", function(group)
    if group:find("^%(XXX%f[^%w]") then return "" end
  end)
  return el
end

return {
  { Inlines = strip, Div = strip_title },
  {
    Para = function(el) if #el.content == 0 then return {} end end,
    BulletList = drop_empty_items,
    OrderedList = drop_empty_items,
  },
}
