"""Define immutable application configuration definitions.

Copyright 2023-present, Marie-Neige Chapel and Joseph Garnier
All rights reserved.

See LICENCE.md file for more information.
"""

# Third-party
from PySide6.QtCore import QStandardPaths

# Standard library
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import final


###############################################################################
@final
@dataclass(frozen=True, slots=True, kw_only=True)
class AppConfig:
    """Store immutable application configuration values.

    Attributes:
        default_language_code (str): Default locale code used by the
          application.
        MAX_RECENT_BATCHES (int): Maximum number of recent batches retained.
        VERSION (str): Application version.
        LOG_FILE_PATH (Path): Log file path for the current execution
          environment.
    """

    default_language_code: str = "en-US"
    max_recent_batches: int = 5
    version: str = "0.9.0.0"
    log_file_path: Path = field(
        init=False,
        default_factory=lambda: AppConfig._determine_log_path(),  # noqa: PLW0108
    )

    @staticmethod
    def _determine_log_path() -> Path:
        """Determine the log file path for the current execution environment.

        Development executions use ``./logs/log.txt``. Frozen application executions
        use ``log.txt`` in Qt's writable application-data location.

        Returns:
            Path: Path to the application log file.
        """
        in_dev_mode = not getattr(sys, "frozen", False)
        if in_dev_mode:
            folder_path = Path("./logs")
        else:
            app_data_location = QStandardPaths.StandardLocation.AppDataLocation
            folder_path = Path(QStandardPaths.writableLocation(app_data_location))
        return folder_path / "app.log"
