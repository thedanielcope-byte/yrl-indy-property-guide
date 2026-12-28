// Live Worker for yourrealtylink.com. GitHub Pages can't send a 410, so this answers for the retired
// pages and passes every other request on these three sections straight through to the site.
import { isGone, goneResponse } from "./gone.js";

export default {
  async fetch(request, env, ctx) {
    ctx.passThroughOnException(); // if anything here ever breaks, visitors still get the normal site
    if (isGone(new URL(request.url).pathname)) return goneResponse(request);
    return fetch(request);
  },
};
