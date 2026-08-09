import logging
import logging.config

from app.core.config import Settings, get_settings

logger = logging.getLogger("travell-planner-system")


def configure_logging(settings: Settings | None = None) -> None:
    """Configure the shared application logger once for the whole process."""
    settings = settings or get_settings()
    level_name = settings.log_level.upper()
    log_level = getattr(logging, level_name, logging.INFO)

    logging_config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "standard": {
                "format": "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
                "datefmt": "%Y-%m-%d %H:%M:%S",
            }
        },
        "handlers": {
            "console": {
                "class": "logging.StreamHandler",
                "level": log_level,
                "formatter": "standard",
                "stream": "ext://sys.stdout",
            }
        },
        "root": {
            "handlers": ["console"],
            "level": log_level,
        },
        "loggers": {
            "nifty-swing-system": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
            "uvicorn.error": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
            "uvicorn.access": {
                "handlers": ["console"],
                "level": log_level,
                "propagate": False,
            },
        },
    }

    logging.config.dictConfig(logging_config)
    logger.setLevel(log_level)
    

def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)