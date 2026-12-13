-- Turns `::: {.rigor title="..."}` into a collapsed callout for the more rigorous tier.
-- The icon set in video.css marks the tier, so the title is only the topic.
function Div(el)
  if not el.classes:includes("rigor") then return nil end
  el.classes:insert("callout-note")
  if el.attributes["collapse"] == nil then el.attributes["collapse"] = "true" end
  local title = el.attributes["title"]
  if title then el.attributes["title"] = title:sub(1, 1):upper() .. title:sub(2) end
  return el
end
