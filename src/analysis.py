from pathlib import Path
from load_data import load_movies
import numpy as np
movies = load_movies()

# 1. Количество прочитанных строк
def count_movies(movies):
    return len(movies)


# 2. Средний бюджет фильма
def get_average_budget(movies):
    return sum(movie["budget"] for movie in movies) / len(movies)


# 3. Самый кассовый жанр
def get_gross_by_genre(movies):
    genre_gross = {}
    for movie in movies:
        genre = movie["genre"]
        genre_gross[genre] = genre_gross.get(genre, 0) + movie["gross"]
    return genre_gross


def get_top_genre(movies):
    genre_gross = get_gross_by_genre(movies)
    return max(genre_gross, key=genre_gross.get)


# 4. Кассовые сборы по годам
def get_gross_by_year(movies):
    year_gross = {}
    for movie in movies:
        year = movie["year"]
        year_gross[year] = year_gross.get(year, 0) + movie["gross"]
    return year_gross


# 5. Сравнение средней прибыли фильмов США и Великобритании
def compare_countries_profit(movies):
    us_profits = []
    uk_profits = []
    for movie in movies:
        profit = movie["gross"] - movie["budget"]
        if movie["country"] == "United States":
            us_profits.append(profit)
        elif movie["country"] == "United Kingdom":
            uk_profits.append(profit)
    us = sum(us_profits) / len(us_profits)
    uk = sum(uk_profits) / len(uk_profits)
    return us, uk


# 6. Средняя чистая прибыль фильма 
def get_average_profit(movies):
    profits = []
    for movie in movies:
        profit = movie["gross"] - movie["budget"]
        profits.append(profit)
    return sum(profits) / len(profits)

us_avg, uk_avg = compare_countries_profit(movies)

text = [
    f"Прочитано строк из файла: {count_movies(movies)}",
    f"Средний бюджет фильма: ${get_average_budget(movies):,.2f}",
    f"Самый кассовый жанр: {get_top_genre(movies)}",
    f"Кассовые сборы в 2019 году: ${get_gross_by_year(movies)[2019]:,.2f}",
    f"Средняя прибыль фильмов в США: ${us_avg:,.2f}",
    f"Средняя прибыль фильмов в Великобритании: ${uk_avg:,.2f}",
    f"Средняя чистая прибыль фильма: ${get_average_profit(movies):,.2f}",
]

report_text = "\n".join(text)

print(report_text)

output_path = Path(__file__).parent.parent / "results" / "answers.txt"
output_path.parent.mkdir(parents=True, exist_ok=True)

with open(output_path, "w", encoding="utf-8") as f:
    f.write(report_text + "\n")

#Numpy

values = np.array([movie['score'] for movie in movies]) 
print(f'Количество отзывов: {values.shape}')
print(f'Средняя оценка: {values.mean():,.2f}, максимальная: {values.max()}')
above_average = values[values > values.mean()]
print(f'Количество значений выше среднего: {len(above_average)}') 
table = np.array([[movie['year'], movie['runtime']] for movie in movies], dtype=int)
print(table.shape)
print(table[:3, :2])

#Графики

import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

charts = Path("charts")

years = list(get_gross_by_year(movies).keys())
gross = list(get_gross_by_year(movies).values())

fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(years, gross, linewidth=2)
ax.set_title("График 'Кассовые сборы фильмов по годам'")
ax.set_xlabel("Год")
ax.set_ylabel("Кассовые сборы")
ax.grid(True)
fig.savefig("charts/by_year.png", dpi=160, bbox_inches="tight")

genre1= list(get_gross_by_genre(movies).keys())
grossgenre = list(get_gross_by_genre(movies).values())

fig, ax = plt.subplots(figsize=(10, 5))
ax.bar(genre1, grossgenre, linewidth=2)
ax.set_title("График 'Кассовые сборы фильмов по жанрам'")
ax.set_xlabel("Жанр")
ax.tick_params(axis="x", rotation=45)
ax.set_ylabel("Кассовые сборы")
ax.grid(True)
fig.savefig("charts/by_genre.png", dpi=160, bbox_inches="tight")

scores = [movie["score"] for movie in movies]
fig, ax = plt.subplots(figsize=(10, 5))
ax.hist(scores, edgecolor="black")
ax.set_title("Распределение оценок фильмов (IMDb)")
ax.set_xlabel("Оценка")
ax.set_ylabel("Количество фильмов")
ax.grid(axis="y")
fig.savefig("charts/score_hist.png", dpi=160, bbox_inches="tight")
plt.close(fig)

budgets = [movie["budget"] for movie in movies]
gross_values = [movie["gross"] for movie in movies]

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(budgets, gross_values, alpha=0.4)
ax.set_title("Зависимость кассовых сборов от бюджета фильма")
ax.set_xlabel("Бюджет, $")
ax.set_ylabel("Кассовые сборы, $")
ax.grid(True)
fig.savefig("charts/budget_vs_gross.png", dpi=160, bbox_inches="tight")
plt.close(fig)







    
    