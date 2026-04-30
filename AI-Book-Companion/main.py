from book_processor.pdf_parser import parse_pdf
from book_processor.text_analyzer import summarize_text
from book_processor.knowledge_graph import generate_graph

# 加载书籍
book_text = parse_pdf("examples/sample_book.pdf")

# 生成摘要
summary = summarize_text(book_text)
print("==== 摘要 ====")
print(summary)

# 生成知识图谱
generate_graph(book_text)
print("知识图谱已生成，查看 output_graph.png")