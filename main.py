from app.ingest import ingest
from app.graph import graph


pdf_path = "data/docs/support.pdf"

ingest(pdf_path)

print("\nCustomer Support Assistant Ready\n")


while True:

    question = input("\nAsk Question: ")

    if question == "exit":
        break

    result = graph.invoke({
        "question": question
    })

    print("\nResponse:\n")

    print(result["response"])
