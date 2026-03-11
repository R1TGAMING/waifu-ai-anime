from gemini_ai import gemini_response
from tts import generate_tts
from speaker import play_audio
import time


def main():

    while True:
        #text = input("Masukan text: ")

        with open("question.txt", "r", errors="ignore", encoding="utf-8") as f:
            content = f.read().strip()

        if content != "":
            print("Sedang membuat TTS...")
            time.sleep(1)
            response = gemini_response(content)

            if response:
                print("AI Text: " + response)

                generate_tts(response)

                print("Berhasil membuat TTS...")

                with open("output.txt", "w") as f:
                    f.write(response)

                time.sleep(0.5)

                play_audio()

                time.sleep(2)

                with open("output.txt", "w") as f:
                    f.truncate(0)

                with open("question.txt", "w") as f:
                    f.truncate(0)
            else:
                print("error")
                continue
        else:
            time.sleep(2)
            print("Menunggu chat...")
        continue


if __name__ == "__main__":
    main()
