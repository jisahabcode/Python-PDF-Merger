from pypdf import PdfWriter

merger = PdfWriter()
pdfs=[]
n=int(input("Enter Number Of Pdf: "))
for i in range(0, n):
    name=input(f"Enter The Name {i+1} Of Pdf: ")
    pdfs.append(name)
for pdf in pdfs:
    merger.append(pdf)

merger.write("out-basic.pdf")
merger.close()