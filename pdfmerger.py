from pypdf import PdfWriter

merger = PdfWriter()
pdfs = []
user =int(input("how many pdf do you ned to merge: "))
for i  in  range(0,user):
    name = input(f"enter the name of the {i +1} pdf :")
    pdfs.append(name)
for pdf in pdfs:
    merger.append(pdf)

merger.write("merged-pdf.pdf")
merger.close()