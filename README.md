# 🌉 Bridge & Road Cost Optimization (Python, Multithreading)

Finds the **cheapest route** to connect a factory and a warehouse on opposite sides of a river, using a bridge and a road. Developed for the **Software Design Patterns** course at Konya Technical University (2025).

## 🧩 Problem
- River width: **600 m**, horizontal distance between factory and warehouse: **800 m**
- Road cost: **$20,000 / 100 m**, bridge cost: **$40,000 / 100 m**
- Where should the bridge be built so the total cost is minimal?

## 🛠️ Approach
The program tries every possible bridge position and calculates the bridge length (Pythagorean theorem) and the remaining road length for each one. It solves the problem in two ways and compares them:
1. **Single-threaded:** A simple loop over all positions
2. **Multi-threaded:** Lengths and costs are computed in parallel threads with Python's `threading` module, and results are written safely with a `Lock`

The total cost curve is plotted with **matplotlib**.

## 📊 Result
| | Value |
|---|---|
| Minimum total cost | **$367,846** |
| Bridge length | 692.6 m |
| Road length | 454 m |

Both versions give the same result. It also matches the analytical optimum: setting the derivative of the cost function to zero gives a bridge offset of 600/√3 ≈ 346 m, and the same minimum cost.

<p align="center"><img src="figures/cost_curve.png" width="70%"></p>

## ▶️ Run
```bash
pip install -r requirements.txt
python cost_optimization.py
```

## 👩‍💻 Author
Ayşe Melek Acar – [GitHub](https://github.com/aysma1) · [LinkedIn](https://www.linkedin.com/in/ayşe-melek-acar-97457232b)
