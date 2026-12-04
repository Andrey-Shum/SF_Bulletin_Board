from pathlib import Path

import av
from django.core.exceptions import ValidationError


MAX_VIDEO_SIZE = 512 * 1024 * 1024  # 512 МБ


def validate_video(value):
    """Проверяет размер, контейнер и кодеки загружаемого видео."""

    if not value:
        return

    if Path(value.name).suffix.lower() != '.mp4':
        raise ValidationError('Допускаются только файлы MP4.')

    if value.size > MAX_VIDEO_SIZE:
        raise ValidationError('Размер видео не должен превышать 512 МБ.')

    original_position = value.tell()
    container = None

    try:
        value.seek(0)
        header = value.read(12)

        # Проверяем сигнатуру MP4 и исключаем контейнер QuickTime MOV.
        if (
            len(header) < 12
            or header[4:8] != b'ftyp'
            or header[8:12] == b'qt  '
        ):
            raise ValidationError('Файл должен быть в формате MP4.')

        value.seek(0)
        container = av.open(value, mode='r')

        video_streams = [
            stream for stream in container.streams
            if stream.type == 'video'
        ]
        audio_streams = [
            stream for stream in container.streams
            if stream.type == 'audio'
        ]

        if not video_streams:
            raise ValidationError('В файле отсутствует видеопоток.')

        if not audio_streams:
            raise ValidationError('В файле отсутствует аудиопоток.')

        if any(
            stream.codec_context.name != 'h264'
            for stream in video_streams
        ):
            raise ValidationError('Видеокодек должен быть H.264.')

        if any(
            stream.codec_context.name != 'aac'
            for stream in audio_streams
        ):
            raise ValidationError('Аудиокодек должен быть AAC.')

    except av.error.FFmpegError as error:
        raise ValidationError(
            'Не удалось прочитать видеофайл. Возможно, он повреждён.'
        ) from error

    finally:
        if container is not None:
            container.close()

        value.seek(original_position)
