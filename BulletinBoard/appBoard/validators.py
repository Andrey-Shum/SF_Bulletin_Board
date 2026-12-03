from pathlib import Path

from django.core.exceptions import ValidationError


MAX_VIDEO_SIZE = 512 * 1024 * 1024  # 512 МБ

ALLOWED_VIDEO_EXTENSIONS = {
    '.mp4', '.mkv', '.mov', '.webm',
    '.avi', '.ts', '.mts', '.m2ts',
    '.mpeg', '.mpg', '.vob',
    '.wmv', '.asf', '.flv',
    '.3gp', '.ogv', '.m4v',
}


def has_transport_stream_signature(header):
    """Проверяет сигнатуру MPEG Transport Stream."""
    return any(
        len(header) > offset + packet_size * 2
        and header[offset] == 0x47
        and header[offset + packet_size] == 0x47
        and header[offset + packet_size * 2] == 0x47
        for packet_size in (188, 192, 204)
        for offset in (0, 4)
    )


def has_video_container_signature(header):
    """Проверяет сигнатуры поддерживаемых видеоконтейнеров."""

    signatures = (
        # MP4, MOV, 3GP, M4V (ISO Base Media File Format)
        len(header) >= 12 and header[4:8] == b'ftyp',

        # MKV, WebM (Matroska / EBML)
        header.startswith(b'\x1a\x45\xdf\xa3'),

        # AVI
        len(header) >= 12
        and header[:4] == b'RIFF'
        and header[8:12] == b'AVI ',

        # WMV, ASF
        header.startswith(
            b'\x30\x26\xb2\x75\x8e\x66\xcf\x11'
            b'\xa6\xd9\x00\xaa\x00\x62\xce\x6c'
        ),

        # FLV
        header.startswith(b'FLV'),

        # OGV (Ogg)
        header.startswith(b'OggS'),

        # MPEG, MPG, VOB
        header.startswith(b'\x00\x00\x01\xba')
        or header.startswith(b'\x00\x00\x01\xb3')
        or header.startswith(b'\x00\x00\x01\x00'),

        # MPEG Transport Stream
        has_transport_stream_signature(header),
    )

    return any(signatures)


def validate_video(value):
    extension = Path(value.name).suffix.lower()

    if extension not in ALLOWED_VIDEO_EXTENSIONS:
        raise ValidationError(
            'Недопустимое расширение видеофайла. '
            'Разрешены MP4, MKV, MOV, WebM, AVI, TS, MTS, '
            'M2TS, MPEG, MPG, VOB, WMV, ASF, FLV, 3GP, OGV и M4V.'
        )

    if value.size > MAX_VIDEO_SIZE:
        raise ValidationError(
            'Размер видеофайла не должен превышать 512 МБ.'
        )

    try:
        position = value.tell()
        value.seek(0)
        header = value.read(1024)
        value.seek(position)
    except (AttributeError, OSError):
        raise ValidationError(
            'Не удалось прочитать содержимое видеофайла.'
        )

    if not has_video_container_signature(header):
        raise ValidationError(
            'Содержимое файла не распознано как один '
            'из поддерживаемых видеоформатов.'
        )
