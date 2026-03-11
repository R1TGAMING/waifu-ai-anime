from TTS.api import TTS
import torch
from g2p_id import G2P
import soundfile as sf
import pyrubberband as pyrb
import numpy as np

torch.set_num_threads(12)

model_path = "./models/models_indonesia.pth"
config_path = "./models/config.json"
speakers_path = "speakers.pth"
speaker = "JV-00264"

tts = TTS(
    model_path=model_path, config_path=config_path, speakers_file_path=speakers_path, 
).to("cpu")

g2p = G2P()


def generate_tts(text):
    text = g2p(text)
    with torch.inference_mode():
        try:
            output = tts.tts(
                text=text, speaker=speaker,  use_fp16=True, 
            )

            audio = np.array(output, dtype=np.float32)

            stretch = pyrb.time_stretch(y=audio, sr=24000, rate=1.2)

            sf.write("output.wav", stretch, samplerate=24000)
        except Exception as e:
            print(e)
