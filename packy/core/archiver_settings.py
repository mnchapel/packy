"""Store the archiving settings used by a batch and the archiver model.

Copyright 2023-present, Marie-Neige Chapel and Joseph Garnier
All rights reserved.

See LICENSE.md file for more information.
"""

# Local application
from packy.core.archiver import Archiver

# Standard library
from dataclasses import dataclass
from typing import override


###########################################################################
@dataclass
class ArchiverSettings:
    """Store the archiving settings used by a batch.

    Attributes:
        format (Archiver.Format): Archive format. Defaults to
            ``Archiver.Format.ZIP``.
        compression_level (Archiver.CompressionLevel): Compression level. Defaults
            to ``Archiver.CompressionLevel.NORMAL``.
        compression_method (Archiver.CompressionMethod): Compression method.
            Defaults to ``Archiver.CompressionMethod.STORE``.
    """

    format: Archiver.Format = Archiver.Format.ZIP
    compression_level: Archiver.CompressionLevel = Archiver.CompressionLevel.NORMAL
    compression_method: Archiver.CompressionMethod = Archiver.CompressionMethod.STORE

    # ---------------------------------------------------------------------
    @override
    def __repr__(self) -> str:
        cls_name = self.__class__.__name__
        return (
            f"{cls_name}(\n"
            f"  format={self.format!r},\n"
            f"  compression_level={self.compression_level!r},\n"
            f"  compression_method={self.compression_method!r}\n"
            f")"
        )

    # ---------------------------------------------------------------------
    @override
    def __str__(self) -> str:
        cls_name = self.__class__.__name__
        return f"{cls_name}({self.format}, {self.compression_level}, {self.compression_method})"

    # ---------------------------------------------------------------------
    @override
    def __format__(self, format_spec: str) -> str:
        return format(str(self), format_spec)
