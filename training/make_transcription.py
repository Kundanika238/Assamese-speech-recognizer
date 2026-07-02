import csv

input_csv = r"D:\Whisper_Translator_New\assamese_dataset\dataset.csv"
output_txt = r"D:\Whisper_Translator_New\assamese_dataset\transcription.txt"

with open(input_csv, "r", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # skip header

    with open(output_txt, "w", encoding="utf-8") as txtfile:
        for row in reader:
            filename = row[0].replace("audio/", "")
            word = row[1]
            txtfile.write(f"{filename}|{word}\n")

print("Done!")