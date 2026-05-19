from app.services.profiler import DataQualityProfiler


def test_profiler_scores_clean_dataset_as_pass():
    csv = b"name,amount,status\nAsha,100,paid\nRavi,200,pending\n"

    report = DataQualityProfiler().profile_csv("sample.csv", csv)

    assert report.status == "pass"
    assert report.row_count == 2
    assert report.column_count == 3
    assert report.quality_score == 100


def test_profiler_detects_missing_values_and_duplicates():
    csv = b"name,amount,status\nAsha,100,paid\nAsha,100,paid\nRavi,,pending\n"

    report = DataQualityProfiler().profile_csv("sample.csv", csv)

    assert report.duplicate_rows == 1
    assert report.missing_cells == 1
    assert report.quality_score < 100
    assert report.recommendations
