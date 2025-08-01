import numpy as np
import matplotlib.pyplot as plt

# 1. Student Exam Scores Analysis 
def student_exam():
    np.random.seed(42) 
    scores = np.random.normal(70, 10, 100)

    plt.scatter(range(len(scores)), scores)
    plt.show()

    plt.hist(scores, bins=10)
    plt.show()

    mean = np.mean(scores)
    std = np.std(scores)
    z = (scores - mean) / std

    outliers = scores[(z > 2) | (z < -2)]
    print(outliers)

# 2. Fruit Sales Distribution 
def fruits():
    fruits = ['Apples', 'Bananas', 'Oranges', 'Grapes', 'Strawberries'] 
    sales = np.random.randint(50, 200, size=5) 
    explode = [0.1 if s == max(sales) else 0 for s in sales]  # Highlight highest

    plt.pie(sales, labels=fruits, explode=explode)
    plt.show()


# 3. Temperature vs. Ice Cream Sales 
def temp_icecream():
    np.random.seed(42)
    temp = np.linspace(20, 35, 30)
    sales = 50 + 2 * temp + np.random.normal(0, 5, 30)

    plt.scatter(temp, sales)

    slope, intercept = np.polyfit(temp, sales, 1)
    plt.plot(temp, slope * temp + intercept, color='red')

    plt.xlabel('C°')
    plt.ylabel('$')
    plt.show()

    correlation = np.corrcoef(temp, sales)
    pearson = correlation[0, 1]
    print("Pearsons:", pearson)

# 4. Income Distribution Across Professions 
def income():
    np.random.seed(42) 
    engineers = np.random.exponential(80000, 100) + 40000 
    teachers = np.random.normal(55000, 8000, 100) 
    artists = np.random.lognormal(10.5, 0.4, 100) 

    data = [engineers, teachers, artists]
    labels = ['Engineers', 'Teachers', 'Artists']
    plt.boxplot(data, labels=labels)

    plt.show()

# 5. Study Hours vs. Exam Scores Regression 
def studyH_exams():
    np.random.seed(42) 
    hours = np.random.uniform(1, 10, 50) 
    scores = 30 + 7 * hours + np.random.normal(0, 5, 50) 

    slope, intercept = np.polyfit(hours, scores, 1)
    regression_line = slope * hours + intercept

    plt.scatter(hours, scores)
    plt.plot(hours, regression_line, color='red')

    plt.xlabel('Study Hours')
    plt.ylabel('Exam Scores')
    plt.show()

    correlation_matrix = np.corrcoef(hours, scores)
    correlation = correlation_matrix[0, 1]
    r2 = correlation**2
    print("R^2:", r2)

# 6. Website Traffic Analysis 
def traffic():
    np.random.seed(42) 
    traffic = np.random.poisson(lam=50, size=744)  # 31 days * 24 hours 

    plt.hist(traffic, bins=20, edgecolor='black')
    plt.show()

    mean= np.mean(traffic)
    std = np.std(traffic)
    z = (traffic - mean) / std

    anomalies = traffic[z > 3]
    print("Anomalous :", anomalies)

# 7. Advertising Spend vs. Revenue 
from scipy.stats import pearsonr
def adv():
    np.random.seed(42) 
    spend = np.linspace(1000, 10000, 12) 
    revenue = 5000 + 2.5 * spend + np.random.normal(0, 1000, 12) 

    plt.scatter(spend, revenue)
    plt.xlabel("Advertising Spend ($)")
    plt.ylabel("Revenue ($)")

    r, p = pearsonr(spend, revenue)
    plt.text(2000, max(revenue) - 2000, f"Pearson's R = {r:.2f}")

    plt.show()


# 8. Movie Genre Popularity 
def movie():
    genres = ['Action', 'Comedy', 'Drama', 'Horror', 'Sci-Fi', 'Romance'] 
    tickets = np.random.randint(5000, 30000, size=6) 
    min_idx = np.argmin(tickets) 
    explode = [0.1 if i == min_idx else 0 for i in range(len(genres))]

    min_idx = np.argmin(tickets)
    explode = [0.1 if i == min_idx else 0 for i in range(len(genres))]

    plt.pie(tickets, labels=genres, autopct='%1.1f%%', explode=explode)
    plt.title("Movie Genre Popularity")
    plt.show()

# 9. Housing Price Analysis 
def housing():
    np.random.seed(42) 
    suburban = np.random.normal(350000, 50000, 100) 
    urban = np.random.lognormal(12.8, 0.3, 100) 
    rural = np.random.exponential(250000, 100) + 150000 

    data = [suburban, urban, rural]
    labels = ['Suburban', 'Urban', 'Rural']

    plt.boxplot(data, labels=labels, vert=True, showfliers=False)
    plt.title("Housing price by neighborhood")
    plt.ylabel("Price ($)")
    plt.show()

    for name, d in zip(labels, data):
        median = np.median(d)
        q1 = np.percentile(d, 25)
        q3 = np.percentile(d, 75)
        iqr = q3 - q1
        print(f"{name} — Median: ${median:,.0f}, IQR: ${iqr:,.0f}")

# 10. Athlete Performance: Age vs. Speed
from scipy.stats import linregress, pearsonr
def athlete():
    np.random.seed(42) 
    age = np.random.randint(18, 40, 40) 
    speed = 10 - 0.15 * age + np.random.normal(0, 0.5, 40) 

    plt.scatter(age, speed)

    slope, intercept, r, p, _ = linregress(age, speed)
    regression_line = slope * age + intercept
    plt.plot(age, regression_line, color='red')

    plt.title('Athlete performance')
    plt.xlabel('Age')
    plt.ylabel('Sprint speed')
    plt.show()

    r, p = pearsonr(age, speed)
    print(f"Pearson's R: {r:.2f}")
    print(f"P value: {p:.4f}")
