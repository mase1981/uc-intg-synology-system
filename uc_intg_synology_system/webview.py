"""
Synology DSM web view entity (opt-in, Remote firmware 2.14.0+).

:copyright: (c) 2024 by Meir Miyara.
:license: MPL-2.0, see LICENSE for more details.
"""

from typing import List

from ucapi import webview
from ucapi_framework import WebViewEntity

from uc_intg_synology_system.config import SynologyConfig
from uc_intg_synology_system.device import SynologyDevice


def create_webview(config: SynologyConfig, device: SynologyDevice) -> List[WebViewEntity]:
    if not config.use_webview:
        return []
    scheme = "https" if config.use_https else "http"
    options = {webview.Options.URL: f"{scheme}://{config.host}:{config.port}"}
    if config.use_https:
        options[webview.Options.TLS] = {"allow_invalid_certificate": True}
    return [WebViewEntity("synology_system_webview", "Synology DSM", options=options, icon="uc:hard-drive")]
