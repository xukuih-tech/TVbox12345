/**
 * TVbox12345 static subscription publisher
 * Version: v2.5.0
 */
export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/healthz") {
      return Response.json({
        ok: true,
        service: "tvbox12345",
        version: "v2.2.0"
      });
    }

    // Serve generated TVBox subscriptions and status files from ./dist.
    return env.ASSETS.fetch(request);
  }
};
