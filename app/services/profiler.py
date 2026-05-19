from io import BytesIO

import pandas as pd

from app.schemas.audit import AuditReport, ColumnProfile


class DataQualityProfiler:
    def profile_csv(self, filename: str, content: bytes) -> AuditReport:
        if not filename.lower().endswith(".csv"):
            raise ValueError("Only CSV files are supported")

        df = pd.read_csv(BytesIO(content))
        if df.empty:
            raise ValueError("CSV file contains no rows")

        row_count = int(len(df))
        column_count = int(len(df.columns))
        duplicate_rows = int(df.duplicated().sum())
        missing_cells = int(df.isna().sum().sum())
        total_cells = max(row_count * column_count, 1)

        column_profiles = [
            ColumnProfile(
                name=str(column),
                inferred_type=str(df[column].dtype),
                missing_count=int(df[column].isna().sum()),
                missing_percent=round(float(df[column].isna().sum() / row_count * 100), 2),
                unique_count=int(df[column].nunique(dropna=True)),
            )
            for column in df.columns
        ]

        missing_penalty = (missing_cells / total_cells) * 55
        duplicate_penalty = (duplicate_rows / max(row_count, 1)) * 25
        sparse_column_penalty = sum(1 for col in column_profiles if col.missing_percent > 40) * 3
        quality_score = round(max(0, 100 - missing_penalty - duplicate_penalty - sparse_column_penalty), 2)

        recommendations = self._recommend(column_profiles, duplicate_rows, quality_score)
        status = "pass" if quality_score >= 85 else "review" if quality_score >= 70 else "fail"

        return AuditReport(
            filename=filename,
            row_count=row_count,
            column_count=column_count,
            duplicate_rows=duplicate_rows,
            missing_cells=missing_cells,
            quality_score=quality_score,
            status=status,
            recommendations=recommendations,
            columns=column_profiles,
        )

    def _recommend(
        self, columns: list[ColumnProfile], duplicate_rows: int, quality_score: float
    ) -> list[str]:
        recommendations: list[str] = []
        if duplicate_rows:
            recommendations.append("Review duplicate rows before downstream processing.")
        for column in columns:
            if column.missing_percent > 20:
                recommendations.append(
                    f"Column '{column.name}' has {column.missing_percent}% missing values; validate source mapping."
                )
        if quality_score < 70:
            recommendations.append("Block automated ingestion until data owner reviews failed quality checks.")
        if not recommendations:
            recommendations.append("Dataset is ready for downstream workflow processing.")
        return recommendations
