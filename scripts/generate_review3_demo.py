"""Generate a non-patient, clear two-medicine demo prescription."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "sample_prescriptions" / "review3_two_medicine_demo.png"
FONT = Path(r"C:\Windows\Fonts\arial.ttf")
BOLD = Path(r"C:\Windows\Fonts\arialbd.ttf")


def main():
    image = Image.new("RGB", (1400, 1120), "white")
    draw = ImageDraw.Draw(image)
    regular, bold = ImageFont.truetype(str(FONT), 37), ImageFont.truetype(str(BOLD), 44)
    draw.rounded_rectangle((55, 45, 1345, 1075), radius=18, outline="#183a5a", width=4)
    draw.text((105, 100), "BPIS REVIEW III — SYNTHETIC ACADEMIC DEMO", font=bold, fill="#173d5a")
    draw.text((105, 190), "PRESCRIPTION", font=bold, fill="black")
    draw.text((105, 270), "Patient: Demo Patient", font=regular, fill="black")
    draw.text((105, 370), "Tab. Paracetamol 500 mg", font=bold, fill="black")
    draw.text((165, 435), "1-0-1", font=regular, fill="black")
    draw.text((165, 490), "5 days", font=regular, fill="black")
    draw.line((105, 565, 1285, 565), fill="#b5c5ce", width=2)
    draw.text((105, 635), "Tab. Cetirizine 10 mg", font=bold, fill="black")
    draw.text((165, 700), "0-0-1", font=regular, fill="black")
    draw.text((165, 755), "3 days", font=regular, fill="black")
    draw.text((105, 980), "Synthetic academic demonstration only. No real patient information.", font=ImageFont.truetype(str(FONT), 23), fill="#4d6472")
    image.save(OUT, "PNG", optimize=True)
    print(OUT)


if __name__ == "__main__":
    main()
