from urllib.parse import urlsplit

import nh3


ALLOWED_IFRAME_HOSTS = {
    'www.youtube.com',
    'www.youtube-nocookie.com',
}


def filter_html_attribute(tag, attribute, value):
    """Разрешает iframe только с HTTPS-видео YouTube."""

    if tag == 'iframe' and attribute == 'src':
        url = urlsplit(value)

        if (
            url.scheme != 'https'
            or url.hostname not in ALLOWED_IFRAME_HOSTS
            or not url.path.startswith('/embed/')
        ):
            return None

    return value


def sanitize_advertisement_content(content):
    """Очищает HTML объявления от небезопасных элементов и атрибутов."""

    return nh3.clean(
        content or '',
        tags={
            'p', 'br', 'h2', 'h3', 'h4',
            'strong', 'em', 'a',
            'ul', 'ol', 'li',
            'blockquote',
            'figure', 'figcaption',
            'div', 'iframe', 'img',
        },
        attributes={
            'a': {'href', 'title'},
            'div': {'style'},
            'iframe': {
                'src', 'style', 'allow',
                'allowfullscreen', 'frameborder',
                'referrerpolicy',
            },
            'img': {'src', 'alt', 'width', 'height'},
        },
        attribute_filter=filter_html_attribute,
        url_schemes={'http', 'https'},
        allowed_classes={
            'figure': {'media', 'image'},
        },
        filter_style_properties={
            'position', 'width', 'height',
            'top', 'left', 'padding-bottom',
        },
    )
