from fpdf import FPDF


class ShirtificatePDF(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 48)
        self.cell(0, 40, text="CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")


def main():
    name = input("Name: ").strip()
    create_shirtificate(name)


def create_shirtificate(name):
    pdf = ShirtificatePDF(orientation="P", format="A4")
    pdf.set_auto_page_break(auto=False, margin=0)
    pdf.add_page()

    pdf.image("shirtificate.png", x=10, y=65, w=190)

    pdf.set_font("Helvetica", "B", 24)
    pdf.set_text_color(255, 255, 255)
    pdf.set_y(135)
    pdf.cell(0, 10, text=f"{name} took CS50", align="C")

    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
