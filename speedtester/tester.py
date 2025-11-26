"""Speed test execution module.
Automatically selects the best server and runs reliable speed tests.
"""
import speedtest
from datetime import datetime
from .utils import bits_to_mbps

THREADS = 4  # Number of threads for download/upload

def run_speed_test(runs: int = 1) -> dict:
    """
    Run a full speed test using the best server automatically.

    Args:
        runs: Number of download/upload runs to average
    Returns:
        Dictionary of results
    """
    st = speedtest.Speedtest(secure=True)

    # Automatically pick the best server
    best = st.get_best_server()

    ping = best['latency']
    downloads, uploads = [], []

    for _ in range(runs):
        downloads.append(st.download(threads=THREADS))
        uploads.append(st.upload(threads=THREADS))

    avg_download = sum(downloads) / len(downloads)
    avg_upload = sum(uploads) / len(uploads)

    result = {
        "timestamp": datetime.now().isoformat(),
        "server": best.get("name", "Unknown"),
        "server_id": best.get("id", "N/A"),
        "sponsor": best.get("sponsor", "Unknown"),
        "country": best.get("country", "Unknown"),
        "ping_ms": round(ping, 2),
        "download_bps": int(avg_download),
        "upload_bps": int(avg_upload),
        "download_mbps": bits_to_mbps(avg_download),
        "upload_mbps": bits_to_mbps(avg_upload),
    }

    return result
