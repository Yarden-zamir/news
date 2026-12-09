import { defineApp, site } from "kitshn";

// news.<zone> is the canonical host; the-riffle.<zone> serves the same files.
export default defineApp(
  site({
    output: "site/public",
    hostname: ["news", "the-riffle"],
    previews: true,
  }),
);
