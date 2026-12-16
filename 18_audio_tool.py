import os
from pydub import AudioSegment

OUTPUT_FOLDER = "processed_audio"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def load_audio():
    file_path = input("Enter audio file path: ").strip().strip('"')

    if not os.path.isfile(file_path):
        print("File not found!")
        return None

    try:
        audio = AudioSegment.from_file(file_path)
        return audio, file_path

    except Exception as error:
        print("Unable to load audio:", error)
        return None


def audio_information():
    result = load_audio()

    if result is None:
        return

    audio, file_path = result

    duration = len(audio) / 1000
    minutes = int(duration // 60)
    seconds = int(duration % 60)

    print("\n===== AUDIO INFORMATION =====")
    print("File:", os.path.basename(file_path))
    print("Duration:", f"{minutes} minutes {seconds} seconds")
    print("Channels:", audio.channels)
    print("Sample rate:", audio.frame_rate, "Hz")
    print("Sample width:", audio.sample_width, "bytes")
    print("File size:", round(os.path.getsize(file_path) / 1024, 2), "KB")


def convert_audio():
    result = load_audio()

    if result is None:
        return

    audio, file_path = result

    output_name = os.path.splitext(
        os.path.basename(file_path)
    )[0] + ".mp3"

    output_path = os.path.join(OUTPUT_FOLDER, output_name)

    audio.export(output_path, format="mp3", bitrate="192k")

    print("Conversion successful!")
    print("Saved to:", output_path)


def adjust_volume():
    result = load_audio()

    if result is None:
        return

    audio, file_path = result

    try:
        change = float(input("Volume change in decibels (+/-): "))

        adjusted_audio = audio + change

        output_name = "adjusted_" + os.path.basename(file_path)
        output_path = os.path.join(OUTPUT_FOLDER, output_name)

        extension = os.path.splitext(file_path)[1].lower().lstrip(".")

        adjusted_audio.export(output_path, format=extension)

        print("Volume adjusted successfully!")
        print("Saved to:", output_path)

    except ValueError:
        print("Please enter a valid number.")

    except Exception as error:
        print("Processing error:", error)


def trim_audio():
    result = load_audio()

    if result is None:
        return

    audio, file_path = result

    try:
        start = float(input("Start time (seconds): "))
        end = float(input("End time (seconds): "))

        if start < 0 or end <= start or end * 1000 > len(audio):
            print("Invalid trimming range!")
            return

        trimmed_audio = audio[int(start * 1000):int(end * 1000)]

        output_name = "trimmed_" + os.path.basename(file_path)
        output_path = os.path.join(OUTPUT_FOLDER, output_name)

        extension = os.path.splitext(file_path)[1].lower().lstrip(".")

        trimmed_audio.export(output_path, format=extension)

        print("Audio trimmed successfully!")
        print("Saved to:", output_path)

    except ValueError:
        print("Please enter valid times.")

    except Exception as error:
        print("Processing error:", error)


def main():
    while True:
        print("\n================================")
        print("       AUDIO PROCESSING TOOL")
        print("================================")
        print("1. Audio information")
        print("2. Convert WAV to MP3")
        print("3. Adjust volume")
        print("4. Trim audio")
        print("5. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            audio_information()

        elif choice == "2":
            convert_audio()

        elif choice == "3":
            adjust_volume()

        elif choice == "4":
            trim_audio()

        elif choice == "5":
            print("Audio tool closed. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()