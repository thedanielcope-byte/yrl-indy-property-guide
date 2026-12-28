// Shared by the live Worker (index.js) and the preview Worker (preview.js).
// archived-paths.json at the repo root is the only list; see archived_pages.py.
import paths from "../../../archived-paths.json";

const GONE = new Set(paths);

// True for /communities/x, /communities/x/, /communities/x/index.html, /resources/x/thank-you/, PDFs under it, etc.
export function isGone(pathname) {
  const parts = pathname.split("/").filter(Boolean);
  return parts.length > 1 && GONE.has(`/${parts[0]}/${parts[1]}/`);
}

const NEXT = {
  communities: ["/communities/", "Browse our community guides"],
  schools: ["/schools/", "See our school district guides"],
  resources: ["/resources/", "Get our free buyer and seller guides"],
};

export function goneResponse(request) {
  const section = new URL(request.url).pathname.split("/")[1];
  const [href, label] = NEXT[section] || ["/", "Go to the homepage"];
  const body = `<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>This page has been retired | Your Realty Link</title>
<style>
body{margin:0;font:16px/1.6 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;color:#1a1a1a;background:#f7f7f7}
main{max-width:560px;margin:12vh auto;padding:0 24px;text-align:center}
img{width:200px;height:auto;margin-bottom:28px}
h1{font-size:1.7rem;line-height:1.25;margin:0 0 12px}
p{margin:0 0 24px;color:#4a4a4c}
p a{color:#c03926}
a.b{display:inline-block;margin:0 6px 12px;padding:12px 22px;border-radius:8px;background:#c03926;color:#fff;font-weight:600;text-decoration:none}
a.o{background:#fff;color:#1a1a1a;box-shadow:inset 0 0 0 1px #cfcfd2}
a.b:focus-visible{outline:3px solid #1a1a1a;outline-offset:2px}
</style>
</head>
<body>
<main>
<a href="/"><img src="/assets/img/yrl-logo.png" alt="Your Realty Link" width="900" height="390"></a>
<h1>This page has been retired</h1>
<p>We took it down to focus on our more detailed guides. Looking for a home or a question answered? Start here, or call us at <a href="tel:3179977404">317-997-7404</a>.</p>
<a class="b" href="${href}">${label}</a><a class="b o" href="/search/">Search homes</a>
</main>
</body>
</html>`;
  return new Response(request.method === "HEAD" ? null : body, {
    status: 410,
    headers: { "content-type": "text/html; charset=utf-8", "cache-control": "public, max-age=3600" },
  });
}
