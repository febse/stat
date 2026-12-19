-- Turns `::: {#video-name title="..."}` into a collapsed callout with a play icon.
--
-- A div is a video box when its id starts with `video-` and it has a title. The title is
-- written once: it is the callout heading ("Video: <title> (click to expand)") and the caption
-- of the numbered video float (`crossref: custom` key `video` in _quarto.yml), so
-- `@video-name` gives "Video 19.1". Add `optional="true"` for optional videos.
-- A `#video-` div without a title is left to Quarto as a plain video float.
function Div(el)
  local title = el.attributes["title"]
  if not el.identifier:match("^video%-") or title == nil then return nil end
  local optional = el.attributes["optional"] == "true"

  local float = pandoc.Div(el.content, pandoc.Attr(el.identifier))
  local caption = pandoc.read(title, "markdown").blocks[1]
  if caption then float.content:insert(pandoc.Para(caption.content)) end

  local suffix = optional and "(optional, click to expand)" or "(click to expand)"
  local attributes = {
    title = "Video: " .. title .. " " .. suffix,
    collapse = el.attributes["collapse"] or "true",
    appearance = el.attributes["appearance"] or "simple",
  }
  -- The `video` class is the hook for the play icon in video.css.
  return pandoc.Div({ float }, pandoc.Attr("", { "video", "callout-note" }, attributes))
end
