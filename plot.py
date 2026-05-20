# plot.py

import matplotlib.pyplot as plt
import seaborn as sns


class Plot:

    # Histogram
    def histogram(self, dataset, column):

        plt.figure(figsize=(8, 5))

        sns.histplot(dataset[column], kde=True)

        plt.title(f"{column} Histogram")

        plt.xlabel(column)

        plt.ylabel("Frequency")

        plt.show()

    # Boxplot
    def boxplot(self, dataset, column):

        plt.figure(figsize=(8, 5))

        sns.boxplot(x=dataset[column])

        plt.title(f"{column} Boxplot")

        plt.show()

    # Scatterplot
    def scatterplot(self, dataset, x_col, y_col):

        plt.figure(figsize=(8, 5))

        sns.scatterplot(
            data=dataset,
            x=x_col,
            y=y_col
        )

        plt.title(f"{x_col} vs {y_col}")

        plt.show()

    # Countplot
    def countplot(self, dataset, column):

        plt.figure(figsize=(8, 5))

        sns.countplot(
            data=dataset,
            x=column
        )

        plt.title(f"{column} Countplot")

        plt.xticks(rotation=45)

        plt.show()

    # Correlation Heatmap
    def heatmap(self, dataset):

        plt.figure(figsize=(12, 8))

        corr = dataset.corr(numeric_only=True)

        sns.heatmap(
            corr,
            annot=True,
            cmap="coolwarm"
        )

        plt.title("Correlation Heatmap")

        plt.show()

    # Pairplot
    def pairplot(self, dataset, quan):

        sns.pairplot(dataset[quan])

        plt.show()

    # Full visualization report
    def full_report(self, dataset, quan):

        for col in quan:

            self.histogram(dataset, col)

            self.boxplot(dataset, col)

        self.heatmap(dataset)