// sockeye.jaybulb.com, passed straight through to the Pages project (still named conway).
export default {
  fetch(request) {
    const url = new URL(request.url);
    url.protocol = "https:";
    url.hostname = "conway-dmd.pages.dev";
    url.port = "";
    return fetch(new Request(url, request));
  },
};
