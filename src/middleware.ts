import { defineMiddleware } from "astro:middleware";

// GB-1-013: in Astro server / EmDash mode, guarantee charset=utf-8 on
// textual responses. Static Cloudflare Pages output is covered by
// public/_headers. Non-textual responses are left untouched.
const TEXTUAL = /^(text\/(html|plain|css)|application\/xml)\b/i;

export const onRequest = defineMiddleware(async (_context, next) => {
  const response = await next();
  const contentType = response.headers.get("content-type");
  if (contentType && TEXTUAL.test(contentType) && !/charset=/i.test(contentType)) {
    response.headers.set("content-type", `${contentType}; charset=utf-8`);
  }
  return response;
});
