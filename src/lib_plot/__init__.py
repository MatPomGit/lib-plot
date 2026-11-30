"""Small offline plot renderer for portable synthetic traces."""
import html
import json
import math

_COLORS = ("#2563eb", "#b45309", "#047857", "#9333ea", "#be123c", "#0369a1", "#475569", "#a16207")

def _validate(data):
    if not isinstance(data, dict) or type(data.get("schema_version")) is not int or data["schema_version"] != 1:
        raise ValueError("unsupported schema")
    if type(data.get("synthetic")) is not bool:
        raise ValueError("synthetic provenance flag required")
    for key in ("title", "x_label", "y_label"):
        if not isinstance(data.get(key), str) or not 1 <= len(data[key]) <= 120:
            raise ValueError("invalid label")
    traces = data.get("traces")
    if not isinstance(traces, list) or not 1 <= len(traces) <= 8:
        raise ValueError("expected 1..8 traces")
    for trace in traces:
        if not isinstance(trace, dict) or not isinstance(trace.get("name"), str) or not 1 <= len(trace["name"]) <= 100:
            raise ValueError("invalid trace name")
        x, y = trace.get("x"), trace.get("y")
        if not isinstance(x, list) or not isinstance(y, list) or not 2 <= len(x) == len(y) <= 10001:
            raise ValueError("invalid trace length")
        if any(type(v) not in (int, float) or not -1e100 <= v <= 1e100 for v in x + y):
            raise ValueError("coordinates must be finite")
        if any(a >= b for a, b in zip(x, x[1:])):
            raise ValueError("x must be strictly increasing")
    return traces

def _bounds(traces, y_range=None):
    xs = [v for t in traces for v in t["x"]]
    ys = [v for t in traces for v in t["y"]]
    lo, hi = min(ys), max(ys)
    if y_range is not None:
        if (not isinstance(y_range, list) or len(y_range) != 2 or
                any(type(v) not in (int, float) or not -1e100 <= v <= 1e100 for v in y_range) or
                not y_range[0] < y_range[1] or lo < y_range[0] or hi > y_range[1]):
            raise ValueError("invalid or excluding y_range")
        lo, hi = y_range
    if lo == hi:
        delta = max(1, abs(lo) * 0.1)
        lo, hi = lo - delta, hi + delta
    return min(xs), max(xs), lo, hi

def _point(x, y, b):
    return 70 + 650 * ((x-b[0])/(b[1]-b[0])), 310 - 270 * ((y-b[2])/(b[3]-b[2]))

def render_svg(data):
    """Render validated traces into standalone SVG; labels are escaped."""
    traces = _validate(data)
    b = _bounds(traces, data.get("y_range"))
    e = html.escape
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 370" role="img" aria-labelledby="plot-title" font-family="sans-serif" fill="#172033">',
             '<rect width="760" height="370" fill="white"/>',
             f'<title id="plot-title">{e(data["title"])}</title>',
             f'<text x="380" y="24" text-anchor="middle" font-size="16">{e(data["title"])}</text>',
             '<path d="M70 40 V310 H720" stroke="#64748b" fill="none"/>']
    for i in range(5):
        x = 70 + i * 162.5
        y = 310 - i * 67.5
        xv = b[0] + i * (b[1]-b[0])/4
        yv = b[2] + i * (b[3]-b[2])/4
        parts += [f'<path d="M70 {y} H720 M{x} 40 V310" stroke="#e2e8f0" fill="none"/>',
                  f'<text x="{x}" y="330" font-size="11" text-anchor="middle">{xv:.3g}</text>',
                  f'<text x="64" y="{y+4}" font-size="11" text-anchor="end">{yv:.3g}</text>']
    parts += [f'<text x="395" y="352" text-anchor="middle" font-size="12">{e(data["x_label"])}</text>',
              f'<text transform="translate(15 175) rotate(-90)" text-anchor="middle" font-size="12">{e(data["y_label"])}</text>']
    for i, trace in enumerate(traces):
        points = " ".join(f"{px:.3f},{py:.3f}" for px, py in (_point(x,y,b) for x,y in zip(trace["x"],trace["y"])))
        parts.append(f'<polyline points="{points}" fill="none" stroke="{_COLORS[i]}" stroke-width="2.5"><title>{e(trace["name"])}</title></polyline>')
    if data["synthetic"]:
        parts.append('<text x="740" y="365" text-anchor="end" font-size="10">Synthetic / illustrative</text>')
    parts.append("</svg>")
    return "".join(parts)

def render_html(data):
    """Offline replay with trace selection, timeline, play/pause and reset."""
    traces = _validate(data)
    b = _bounds(traces, data.get("y_range"))
    # Only validated fields are embedded, never arbitrary source metadata.
    payload = {"bounds": b, "traces": [{"name": t["name"], "x": t["x"], "y": t["y"]} for t in traces]}
    encoded = json.dumps(payload, allow_nan=False, ensure_ascii=True).replace("<", "\\u003c").replace(">", "\\u003e").replace("&", "\\u0026")
    options = "".join(f'<option value="{i}">{html.escape(t["name"])}</option>' for i,t in enumerate(traces))
    legend = " ".join(f'<span style="color:{_COLORS[i]}">● {html.escape(t["name"])}</span>' for i,t in enumerate(traces))
    note = "Synthetic demonstration; not empirical evidence." if data["synthetic"] else "Recorded data; provenance and validation must be checked separately."
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            '<title>Offline trace replay</title><style>body{font:16px system-ui;margin:1rem auto;padding:0 12px;max-width:820px;color:#172033;background:#fff}'
            'svg{width:100%;height:auto}button,select{font:inherit;padding:.45rem;margin:.25rem}input[type=range]{width:100%}span{margin-right:1rem}</style>'
            '<h1>Trace replay</h1><p>' + note + '</p><div id="chart">' + render_svg(data) + '</div><p>' + legend + '</p>'
            '<label>Trace <select id="trace">' + options + '</select></label>'
            '<button id="play">Play</button><button id="reset">Reset</button>'
            '<p><label for="step">Time cursor</label> <output id="value" aria-live="polite"></output>'
            '<input id="step" type="range" min="0" value="0" step="1"></p>'
            '<script id="payload" type="application/json">' + encoded + '</script>'
            '<script>(()=>{const d=JSON.parse(document.getElementById("payload").textContent),'
            's=document.getElementById("trace"),r=document.getElementById("step"),v=document.getElementById("value"),'
            'p=document.getElementById("play"),svg=document.querySelector("#chart svg"),'
            'm=document.createElementNS("http://www.w3.org/2000/svg","circle");'
            'm.setAttribute("r","5");m.setAttribute("fill","#111827");svg.appendChild(m);let timer=null;'
            'function stop(){if(timer!==null)clearInterval(timer);timer=null;p.textContent="Play"}'
            'function draw(){const t=d.traces[Number(s.value)],i=Math.min(Number(r.value),t.x.length-1),b=d.bounds;'
            'm.setAttribute("cx",70+650*(t.x[i]-b[0])/(b[1]-b[0]));'
            'm.setAttribute("cy",310-270*(t.y[i]-b[2])/(b[3]-b[2]));'
            'v.textContent="x = "+t.x[i].toPrecision(4)+"; y = "+t.y[i].toPrecision(4)}'
            'function reset(){stop();r.max=d.traces[Number(s.value)].x.length-1;r.value=0;draw()}'
            's.addEventListener("change",reset);r.addEventListener("input",()=>{stop();draw()});'
            'document.getElementById("reset").addEventListener("click",reset);'
            'p.addEventListener("click",()=>{if(timer!==null){stop();return}if(Number(r.value)>=Number(r.max))r.value=0;'
            'draw();p.textContent="Pause";timer=setInterval(()=>{if(Number(r.value)>=Number(r.max)){stop();return}'
            'r.value=Number(r.value)+1;draw()},80)});'
            'window.addEventListener("lib-plot:replace-y",event=>{const ys=event.detail,b=d.bounds;'
            'if(!Array.isArray(ys)||ys.length!==d.traces.length||!ys.every((a,j)=>'
            'Array.isArray(a)&&a.length===d.traces[j].x.length&&a.every(y=>Number.isFinite(y)&&y>=b[2]&&y<=b[3])))return;'
            'const lines=svg.querySelectorAll("polyline");'
            'ys.forEach((a,j)=>{const t=d.traces[j];t.y=a.slice();'
            'lines[j].setAttribute("points",t.x.map((x,i)=>(70+650*(x-b[0])/(b[1]-b[0])).toFixed(3)+","+'
            '(310-270*(a[i]-b[2])/(b[3]-b[2])).toFixed(3)).join(" "))});reset()});'
            'reset()})();</script></html>')
