// Preview only: a noindexed copy of the whole site with the same 410 rules, on workers.dev.
import { isGone, goneResponse } from "./gone.js";

export default {
  async fetch(request, env) {
    const res = isGone(new URL(request.url).pathname) ? goneResponse(request) : await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    out.headers.set("x-robots-tag", "noindex, nofollow");
    return out;
  },
};
