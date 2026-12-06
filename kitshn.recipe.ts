import { cfApp, defineApp } from "kitshn";

// news.<zone> is the canonical host; the-riffle.<zone> serves the same files.
export default defineApp(
  cfApp({
    assets: "site/public",
    hostname: ["news", "the-riffle"],
    previews: true,
  }),
);
