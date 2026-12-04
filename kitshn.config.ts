import { defineApp } from "kitshn";

// news.yarden-zamir.com is the canonical host; the-riffle.yarden-zamir.com serves the same files.
export default defineApp({
  "cf-app": {
    assets: { folder: "site/public" },
    hostname: ["news.yarden-zamir.com", "the-riffle.yarden-zamir.com"],
  },
  previews: { hostname: "news-pr-{pr}.yarden-zamir.com" },
});
