#!/usr/bin/env python3
"""
Resume GUI — EXACT style/format like the referred PDF (single column, black & white, bold section headers),
with on-screen preview and PDF export.

- Tkinter GUI (no extra install).
- PDF export via reportlab (pip install reportlab).
- Fonts: Times New Roman (falls back to Times/Serif).
- Sections identical to the reference:
  1) RESUME title + Name/Contact
  2) Career Objective
  3) Work Experience
  4) Technical Skill
  5) Role & Responsibilities
  6) Final Year Project
  7) Education
  8) Personal Details
  9) Declaration
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import textwrap

# PDF export (reportlab)
try:
    from reportlab.lib.pagesizes import A4
    from reportlab.pdfgen import canvas as pdf_canvas
except Exception:
    A4 = None
    pdf_canvas = None

def wrap_lines(text, width=90):
    lines = []
    for para in text.split("\n"):
        if not para.strip():
            lines.append("")
            continue
        lines.extend(textwrap.wrap(para, width=width, replace_whitespace=False))
    return lines

class ResumeGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Resume — Exact Style (Single Column)")
        self.geometry("1200x700")

        # Left form and right preview
        form = ttk.Frame(self, padding=12)
        form.pack(side=tk.LEFT, fill=tk.Y)
        right = ttk.Frame(self, padding=12)
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.preview = tk.Text(right, wrap=tk.NONE, font=("Courier New", 11))
        self.preview.pack(fill=tk.BOTH, expand=True)
        yscroll = ttk.Scrollbar(self.preview, orient=tk.VERTICAL, command=self.preview.yview)
        self.preview.configure(yscrollcommand=yscroll.set)
        yscroll.pack(side=tk.RIGHT, fill=tk.Y)

        # Prefill values
        self.name = tk.StringVar(value="Vaibhavi Patil")
        self.address = tk.StringVar(value="India")
        self.phones = tk.StringVar(value="")
        self.email = tk.StringVar(value="vaibhavipatil169@gmail.com")

        self.career_objective = tk.StringVar(value=(
            "To pursue a career in the software industry where I can leverage my skills in programming, "
            "web development, and data analytics along with hands-on engineering experience in automation, "
            "robotics, and battery systems to contribute to the growth of the organization."
        ))

        default_work = (
            "Python Developer Intern — CodeAlpha (Jan 2025 – Feb 2025)\n"
            "• Developed Python scripts for automation and data handling.\n"
            "• Implemented small features and followed coding best practices.\n"
            "• Gained practical exposure to real-world Python development tasks.\n\n"
            "Trainee Engineer — Geon (Apr 2025 – Present)\n"
            "• Conducted Internal Resistance and Open Circuit Voltage (OCV) testing of EV battery modules.\n"
            "• Performed Insulation Testing to ensure safety compliance.\n"
            "• Assisted in battery pack assembly and validation processes.\n"
            "• Worked with KUKA robots for automation and handling tasks.\n"
            "• Contributed to software-driven improvements in testing and production systems.\n"
        )
        self.work_experience = tk.StringVar(value=default_work)

        default_skills = (
            "• Programming: Python, C, MATLAB\n"
            "• Web Development: HTML, CSS, JavaScript\n"
            "• Databases: MySQL\n"
            "• Data Analytics: Power BI, Advanced Excel\n"
            "• Software Tools: GitHub, VS Code, Jupyter Notebook, MS Office\n"
            "• Emerging Tech: Generative AI, Automation, Robotics (KUKA)\n"
            "• Core Engineering: Internal Resistance Testing, OCV Testing, Insulation Testing, Pack Assembly"
        )
        self.technical_skills = tk.StringVar(value=default_skills)

        default_roles = (
            "• Collaborated with cross-functional teams to enhance production through software and automation.\n"
            "• Supported engineering operations with scripts and data analysis.\n"
            "• Ensured adherence to safety and quality standards."
        )
        self.roles_resp = tk.StringVar(value=default_roles)

        self.final_year_project = tk.StringVar(value=(
            "• Arduino – Automated Toll Gate System using IR sensors and Arduino UNO.\n"
            "• Arduino – Traffic Light Controller using microcontroller and sensors.\n"
            "• Wind Tree Turbine – Modeled an energy system using MATLAB/Simulink and CAD."
        ))

        default_edu = (
            "Bachelor of Technology (Electronics Engineering)\n"
            "M.S. Bidve Engineering College, Latur (2022 – Present)\n\n"
            "HSC — Maharashtra State Board\n"
            "SSC — Maharashtra State Board"
        )
        self.education = tk.StringVar(value=default_edu)

        default_personal = (
            "• Date Of Birth : 11th April, 2005\n"
            "• Gender : Female\n"
            "• Nationality : Indian\n"
            "• Marital Status : Unmarried\n"
            "• Languages Known : English, Hindi, Marathi\n"
            "• Strengths : Self Motivated, Problem Solver, Adaptable, Quick Learner"
        )
        self.personal = tk.StringVar(value=default_personal)

        self.declaration = tk.StringVar(value=(
            "I, Vaibhavi Patil, hereby declare that the information contained herein is true and correct to the best of my knowledge and belief."
        ))

        def add_field(label, var, height=4):
            lf = ttk.LabelFrame(form, text=label)
            lf.pack(fill=tk.X, pady=6)
            if height == 1:
                entry = ttk.Entry(lf, textvariable=var)
                entry.pack(fill=tk.X, padx=6, pady=6)
            else:
                txt = tk.Text(lf, height=height, wrap=tk.WORD)
                txt.pack(fill=tk.X, padx=6, pady=6)
                txt.insert("1.0", var.get())
                def on_key(e, v=var, t=txt):
                    v.set(t.get("1.0", tk.END).rstrip())
                    self.render_preview()
                txt.bind("<KeyRelease>", on_key)
                var._widget = txt

        add_field("Name", self.name, 1)
        add_field("Address", self.address, 1)
        add_field("Phone(s)", self.phones, 1)
        add_field("Email", self.email, 1)
        add_field("Career Objective", self.career_objective, 4)
        add_field("Work Experience", self.work_experience, 10)
        add_field("Technical Skill", self.technical_skills, 8)
        add_field("Role & Responsibilities", self.roles_resp, 6)
        add_field("Final Year Project", self.final_year_project, 6)
        add_field("Education", self.education, 6)
        add_field("Personal Details", self.personal, 7)
        add_field("Declaration", self.declaration, 3)

        btns = ttk.Frame(form)
        btns.pack(fill=tk.X, pady=8)
        ttk.Button(btns, text="Preview", command=self.render_preview).pack(side=tk.LEFT)
        ttk.Button(btns, text="Export PDF", command=self.export_pdf).pack(side=tk.LEFT, padx=8)

        self.render_preview()

    def render_preview(self):
        self.preview.delete("1.0", tk.END)
        add = self.preview.insert
        name = self.name.get().strip()
        address = self.address.get().strip()
        phones = self.phones.get().strip()
        email = self.email.get().strip()

        add("1.0", "RESUME\n\n")
        add(tk.END, f"{name}\n")
        if address:
            add(tk.END, f"    {address}\n")
        if phones:
            add(tk.END, f"{phones}\n")
        if email:
            add(tk.END, f"{email}\n")

        add(tk.END, "\n   Career Objective\n\n")
        for line in wrap_lines(self.career_objective.get(), 95):
            add(tk.END, line + "\n")

        add(tk.END, "\n      Work Experience\n\n")
        add(tk.END, self.work_experience.get().rstrip() + "\n\n")

        add(tk.END, "       Technical Skill\n\n")
        add(tk.END, self.technical_skills.get().rstrip() + "\n\n")

        add(tk.END, "      Role & Responsibiliies\n\n")
        add(tk.END, self.roles_resp.get().rstrip() + "\n\n")

        add(tk.END, "   Final Year Project\n\n")
        add(tk.END, self.final_year_project.get().rstrip() + "\n\n")

        add(tk.END, "    Education\n\n")
        add(tk.END, self.education.get().rstrip() + "\n\n")

        add(tk.END, "   Personal Details\n\n")
        add(tk.END, self.personal.get().rstrip() + "\n\n")

        add(tk.END, "\nDeclaration\n\n")
        add(tk.END, self.declaration.get().rstrip() + "\n\n")

    def export_pdf(self):
        if pdf_canvas is None:
            messagebox.showerror("PDF", "reportlab not installed. Run: pip install reportlab")
            return
        path = filedialog.asksaveasfilename(
            title="Save PDF",
            defaultextension=".pdf",
            filetypes=[("PDF", "*.pdf")],
            initialfile="Vaibhavi_Patil_Resume.pdf",
        )
        if not path:
            return
        c = pdf_canvas.Canvas(path, pagesize=A4)
        width, height = A4

        title_font = "Times-Bold"
        head_font = "Times-Bold"
        body_font = "Times-Roman"

        y = height - 50
        c.setFont(title_font, 16)
        c.drawCentredString(width/2, y, "RESUME")
        y -= 30

        c.setFont(head_font, 12)
        c.drawString(50, y, self.name.get())
        y -= 15
        c.setFont(body_font, 10)
        if self.address.get().strip():
            c.drawString(50, y, self.address.get())
            y -= 15
        if self.phones.get().strip():
            c.drawString(50, y, self.phones.get())
            y -= 15
        if self.email.get().strip():
            c.drawString(50, y, self.email.get())
            y -= 20

        def section(title):
            nonlocal y
            c.setFont(head_font, 12)
            c.drawString(50, y, title)
            y -= 18
            c.setFont(body_font, 10)

        def draw_multiline(text, indent=60, max_width_chars=105, leading=14):
            nonlocal y
            lines = wrap_lines(text, width=max_width_chars)
            for line in lines:
                if y < 60:
                    c.showPage()
                    y = height - 50
                    c.setFont(body_font, 10)
                c.drawString(indent, y, line)
                y -= leading

        section("Career Objective")
        draw_multiline(self.career_objective.get()); y -= 6

        section("Work Experience")
        draw_multiline(self.work_experience.get()); y -= 6

        section("Technical Skill")
        draw_multiline(self.technical_skills.get()); y -= 6

        section("Role & Responsibiliies")
        draw_multiline(self.roles_resp.get()); y -= 6

        section("Final Year Project")
        draw_multiline(self.final_year_project.get()); y -= 6

        section("Education")
        draw_multiline(self.education.get()); y -= 6

        section("Personal Details")
        draw_multiline(self.personal.get()); y -= 6

        section("Declaration")
        draw_multiline(self.declaration.get())

        c.save()
        messagebox.showinfo("PDF", f"Saved: {path}")

if __name__ == "__main__":
    app = ResumeGUI()
    app.mainloop()
