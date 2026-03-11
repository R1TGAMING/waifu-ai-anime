import pyaudio
import wave


WAV_FILE = "./output.wav"
CHUNK = 1024
output_index = 5
p = pyaudio.PyAudio()

def check_devices():
    info = p.get_host_api_info_by_index(0)
    numdevices = info.get('deviceCount')

    for i in range(0, numdevices):
        dev = p.get_device_info_by_host_api_device_index(0, i)
        print(f"Device {i}: {dev['name']} - Input Channels: {dev['maxInputChannels']}, Output Channels: {dev['maxOutputChannels']}")
        
def play_audio():
    wf = wave.open(WAV_FILE, "rb")

    print(wf.getframerate())

    stream = p.open(
        format=p.get_format_from_width(wf.getsampwidth()),
        channels=wf.getnchannels(),
        rate=wf.getframerate(),
        output=True,
        output_device_index=output_index,
    )

    print("Mengirim WAV File...")

    data = wf.readframes(CHUNK)
    print(f"Mengirim {len(data)} bytes audio")

    while len(data) > 0:
        stream.write(data)
        data = wf.readframes(CHUNK)

    print("✅ Selesai.")
