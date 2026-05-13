# univariate.py

import pandas as pd
import numpy as np


class Univariate:

    # Separate quantitative and qualitative columns
    def quanQual(self, dataset):

        quan = []
        qual = []

        for col in dataset.columns:

            if dataset[col].dtype in ["int64", "float64"]:
                quan.append(col)
            else:
                qual.append(col)

        return quan, qual

    # Descriptive analysis
    def descriptive_analysis(self, dataset, quan):

        descriptive = pd.DataFrame(
            index=[
                "Mean",
                "Median",
                "Mode",
                "Q1:25%",
                "Q2:50%",
                "Q3:75%",
                "99%",
                "Q4:100%",
                "IQR",
                "1.5rule",
                "Lesser",
                "Greater",
                "Min",
                "Max",
                "IsLesserOutlierPresent",
                "IsGreaterOutlierPresent",
                "LesserOutlierDifference",
                "GreaterOutlierDifference"
            ],
            columns=quan
        )

        # Calculate statistics
        for col in quan:

            descriptive.loc["Mean", col] = dataset[col].mean()

            descriptive.loc["Median", col] = dataset[col].median()

            descriptive.loc["Mode", col] = dataset[col].mode()[0]

            descriptive.loc["Q1:25%", col] = dataset[col].quantile(0.25)

            descriptive.loc["Q2:50%", col] = dataset[col].quantile(0.50)

            descriptive.loc["Q3:75%", col] = dataset[col].quantile(0.75)

            descriptive.loc["99%", col] = np.percentile(
                dataset[col].dropna(),
                99
            )

            descriptive.loc["Q4:100%", col] = dataset[col].max()

            # IQR
            descriptive.loc["IQR", col] = (
                descriptive.loc["Q3:75%", col]
                - descriptive.loc["Q1:25%", col]
            )

            # 1.5 rule
            descriptive.loc["1.5rule", col] = (
                1.5 * descriptive.loc["IQR", col]
            )

            # Lower boundary
            descriptive.loc["Lesser", col] = (
                descriptive.loc["Q1:25%", col]
                - descriptive.loc["1.5rule", col]
            )

            # Upper boundary
            descriptive.loc["Greater", col] = (
                descriptive.loc["Q3:75%", col]
                + descriptive.loc["1.5rule", col]
            )

            descriptive.loc["Min", col] = dataset[col].min()

            descriptive.loc["Max", col] = dataset[col].max()

            # Check lower outlier
            descriptive.loc["IsLesserOutlierPresent", col] = (
                descriptive.loc["Min", col]
                < descriptive.loc["Lesser", col]
            )

            # Check upper outlier
            descriptive.loc["IsGreaterOutlierPresent", col] = (
                descriptive.loc["Max", col]
                > descriptive.loc["Greater", col]
            )

            # Lower outlier difference
            if descriptive.loc["Min", col] < descriptive.loc["Lesser", col]:

                descriptive.loc["LesserOutlierDifference", col] = (
                    descriptive.loc["Lesser", col]
                    - descriptive.loc["Min", col]
                )

            else:

                descriptive.loc["LesserOutlierDifference", col] = 0

            # Upper outlier difference
            if descriptive.loc["Max", col] > descriptive.loc["Greater", col]:

                descriptive.loc["GreaterOutlierDifference", col] = (
                    descriptive.loc["Max", col]
                    - descriptive.loc["Greater", col]
                )

            else:

                descriptive.loc["GreaterOutlierDifference", col] = 0

        # Lesser outlier list
        lesser_outliers = [

            {
                "column": col,
                "lesser_diff": float(
                    descriptive.loc[
                        "LesserOutlierDifference",
                        col
                    ]
                )
            }

            for col in quan

            if descriptive.loc[
                "IsLesserOutlierPresent",
                col
            ]
        ]

        # Greater outlier list
        greater_outliers = [

            {
                "column": col,
                "greater_diff": float(
                    descriptive.loc[
                        "GreaterOutlierDifference",
                        col
                    ]
                )
            }

            for col in quan

            if descriptive.loc[
                "IsGreaterOutlierPresent",
                col
            ]
        ]

        return descriptive, lesser_outliers, greater_outliers

    # Replace lesser outliers
    def replace_lesser_outlier(
        self,
        dataset,
        descriptive,
        lesser_outliers
    ):

        for item in lesser_outliers:

            col = item["column"]

            dataset.loc[
                dataset[col]
                < descriptive.loc["Lesser", col],
                col
            ] = descriptive.loc["Lesser", col]

        return dataset

    # Replace greater outliers
    def replace_greater_outlier(
        self,
        dataset,
        descriptive,
        greater_outliers
    ):

        for item in greater_outliers:

            col = item["column"]

            dataset.loc[
                dataset[col]
                > descriptive.loc["Greater", col],
                col
            ] = descriptive.loc["Greater", col]

        return dataset