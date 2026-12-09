from davidkhala.microsoft.graph import BASE_URL
from davidkhala.microsoft.graph.api import Graph
from davidkhala.utils.http_request.stream import Request as StreamRequest
from requests.exceptions import HTTPError
from urllib3 import HTTPResponse


class GraphHTTP(Graph):

    def get_item(self, site: str, drive: str, path: str):
        url = f"{BASE_URL}/sites/{site}/drives/{drive}/root:/{path}"
        return self.request(url, method="GET")

    def exist(self, site: str, drive: str, path: str):
        try:
            return self.get_item(site, drive, path)
        except HTTPError as err:
            if err.response is not None and err.response.status_code == 404:
                return None
            raise

    def read_stream_by(self, site: str, drive: str, item_id: str) -> HTTPResponse:
        """
        Expect session open before stream
        Expect session close after stream
        """
        req = StreamRequest(self)
        url = f"{BASE_URL}/sites/{site}/drives/{drive}/items/{item_id}/content"
        resp = req.request(url, "GET")
        resp.raw.decode_content = True
        return resp.raw

    def read_stream(self, site: str, drive: str, path: str) -> HTTPResponse:

        item = self.get_item(site, drive, path)['id']
        return self.read_stream_by(site, drive, item)
