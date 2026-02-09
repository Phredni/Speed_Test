# speed_test.py

import speedtest

def check_internet_speed():
    st = speedtest.Speedtest()
    
    print("Testing speed...")

    download_speed = st.download() / 1_000_000  # Convert to Mbps 
    upload_speed = st.upload() / 1_000_000  # Convert to Mbps
    
    st.get_best_server()
    ping = st.results.ping

    return{
        "download_speed": round(download_speed, 2),
        "upload_speed": round(upload_speed, 2),
        "ping": round(ping, 2)
        }

Speed = check_internet_speed()
print(f"Download Speed: {Speed['download_speed']} Mbps")
print(f"Upload Speed: {Speed['upload_speed']} Mbps")
print(f"Ping: {Speed['ping']} ms")