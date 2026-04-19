# Sales Report Automation with Python

This project automates the analysis of sales data, generating reports, charts, and Excel files automatically.

---

## Features

* Read data from a CSV file
* Data cleaning and preprocessing
* Calculation of key metrics:

  * Total revenue
  * Revenue by product
  * Revenue by customer
  * Average ticket
* Automatic chart generation
* Report creation in `.txt` format
* Export to Excel with multiple sheets

---

## Technologies Used

* Python
* pandas
* matplotlib
* openpyxl

---

## Project Structure

```
project/
├── vendas.csv
├── automacao_relatorios.py
├── relatorio.txt
├── relatorio.xlsx
├── grafico_produto.png
├── grafico_cliente.png
```

---

## Sample Data (CSV)

```
data,cliente,produto,quantidade,preco_unitario
2026-01-01,João,Mouse,2,50
2026-01-02,Maria,Teclado,1,120
2026-01-03,João,Mouse,1,70
```

---

## How to Run

1. Clone the repository:

```
git clone https://github.com/your-username/your-repository.git
```

2. Install dependencies:

```
pip install pandas matplotlib openpyxl
```

3. Run the script:

```
python automacao_relatorios.py
```

---

## Generated Outputs

After execution, the system automatically generates:

* `relatorio.txt` with the analysis summary
* `grafico_produto.png` showing revenue by product
* `grafico_cliente.png` showing revenue by customer
* `relatorio.xlsx` containing organized data in multiple sheets

---

## Author

Developed by Raphael

---

## Project Goal

This project was created to practice data analysis and task automation using Python, simulating a real-world sales data processing scenario.
