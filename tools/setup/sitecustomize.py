"""Installed into C:\\AI\\venv only; Python runs it at startup.

This PC's Windows certificate store holds an entry Python cannot parse, so building any default
TLS context fails with "ASN1 bad tag value met" and ComfyUI cannot start. Load the certifi root
certificates instead of the Windows store. Certificate and hostname checks stay on.
"""
import ssl

import certifi


def _load_certifi_roots(self, storename, purpose):
    if storename == "ROOT":
        self.load_verify_locations(cafile=certifi.where())


ssl.SSLContext._load_windows_store_certs = _load_certifi_roots
