#!/usr/bin/env python3
import importlib.util, pathlib, tempfile
spec = importlib.util.spec_from_file_location("c", pathlib.Path(__file__).with_name("check-staging-pages.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
with tempfile.TemporaryDirectory() as d:
    r = pathlib.Path(d)
    (r/"public/staging/bad").mkdir(parents=True)
    (r/"public/staging/bad/index.html").write_text('<html><head><link href="style.css"></head><body><a href="request-pickup">x</a></body></html>')
    (r/"public/_headers").write_text("/\n  Content-Type: text/html\n")
    errs = mod.check(r)
    assert len(errs) >= 3, errs  # noindex + 2 relative + header rule
    (r/"public/staging/bad/index.html").write_text('<html><head><meta name="robots" content="noindex,nofollow"><link href="/style.css"></head><body><a href="/request-pickup">x</a></body></html>')
    (r/"public/_headers").write_text("/staging/*\n  X-Robots-Tag: noindex, nofollow\n")
    assert mod.check(r) == [], mod.check(r)
print("test-check-staging-pages: known-bad rejected, good passes")
