# bivariate.py

import pandas as pd
import numpy as np
from scipy.stats import pearsonr
from scipy.stats import spearmanr
from scipy.stats import chi2_contingency


class Bivariate:

    # Numerical vs Numerical Relationship
    def numerical_relationship(self, dataset, col1, col2):

        pearson_corr, pearson_pvalue = pearsonr(
            dataset[col1],
            dataset[col2]
        )

        spearman_corr, spearman_pvalue = spearmanr(
            dataset[col1],
            dataset[col2]
        )

        result = {
            "Column1": col1,
            "Column2": col2,

            "PearsonCorrelation": pearson_corr,
            "PearsonPValue": pearson_pvalue,

            "SpearmanCorrelation": spearman_corr,
            "SpearmanPValue": spearman_pvalue
        }

        return result

    # Categorical vs Categorical Relationship
    # Categorical vs Categorical Relationship
    def categorical_relationship(self, dataset, col1, col2):
        contingency_table = pd.crosstab(
            dataset[col1],
            dataset[col2]
        )

        chi2, pvalue, dof, expected = chi2_contingency(
            contingency_table
        )

        result = {

            "Column1": col1,

            "Column2": col2,

            "ChiSquareValue": chi2,

            "PValue": pvalue,

            "DegreeOfFreedom": dof,

            "ExpectedFrequency": expected
        }

        return result

    # Numerical vs Categorical
    def numerical_categorical_relationship(
        self,
        dataset,
        numerical_col,
        categorical_col
    ):

        grouped_data = dataset.groupby(
            categorical_col
        )[numerical_col].mean()

        result = grouped_data.reset_index()

        return result

    # Correlation matrix
    def correlation_matrix(self, dataset, quan):

        corr_matrix = dataset[quan].corr()

        return corr_matrix

    # Get highly correlated features
    def highly_correlated_features(
        self,
        dataset,
        quan,
        threshold=0.7
    ):

        corr_matrix = dataset[quan].corr()

        correlated_features = []

        for i in range(len(corr_matrix.columns)):

            for j in range(i):

                correlation_value = abs(
                    corr_matrix.iloc[i, j]
                )

                if correlation_value > threshold:

                    correlated_features.append({

                        "Feature1":
                        corr_matrix.columns[i],

                        "Feature2":
                        corr_matrix.columns[j],

                        "Correlation":
                        correlation_value
                    })

        return correlated_features

    # Full bivariate report
    def full_bivariate_report(
        self,
        dataset,
        quan,
        qual
    ):

        report = {}

        # Numerical vs Numerical
        numerical_results = []

        for i in range(len(quan)):

            for j in range(i + 1, len(quan)):

                result = self.numerical_relationship(
                    dataset,
                    quan[i],
                    quan[j]
                )

                numerical_results.append(result)

        report["NumericalRelationships"] = numerical_results

        # Categorical vs Categorical
        categorical_results = []

        for i in range(len(qual)):

            for j in range(i + 1, len(qual)):

                result = self.categorical_relationship(
                    dataset,
                    qual[i],
                    qual[j]
                )

                categorical_results.append(result)

        report["CategoricalRelationships"] = categorical_results

        # Correlation matrix
        report["CorrelationMatrix"] = self.correlation_matrix(
            dataset,
            quan
        )

        # Highly correlated features
        report["HighlyCorrelatedFeatures"] = (
            self.highly_correlated_features(
                dataset,
                quan
            )
        )

        return report