import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

from app.core.logging import get_logger

logger = get_logger(__name__)


class RequestLoggerMiddleware(BaseHTTPMiddleware):
    """
    Middleware to log every HTTP request and response.
    """

    async def dispatch(
        self,
        request: Request,
        call_next,
    ) -> Response:

        start_time = time.time()

        client_ip = (
            request.client.host
            if request.client
            else "Unknown"
        )

        method = request.method
        url = str(request.url)

        logger.info(
            f"Incoming Request | "
            f"{method} | "
            f"{url} | "
            f"IP={client_ip}"
        )

        try:

            response = await call_next(request)

        except Exception as ex:

            process_time = round(
                (time.time() - start_time) * 1000,
                2,
            )

            logger.exception(
                f"Unhandled Exception | "
                f"{method} | "
                f"{url} | "
                f"{process_time} ms | "
                f"{str(ex)}"
            )

            raise ex

        process_time = round(
            (time.time() - start_time) * 1000,
            2,
        )

        logger.info(
            f"Response | "
            f"{response.status_code} | "
            f"{method} | "
            f"{url} | "
            f"{process_time} ms"
        )

        response.headers["X-Process-Time"] = str(process_time)

        return response