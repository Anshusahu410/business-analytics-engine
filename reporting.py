
import os
import json
import logging
from datetime import datetime

from config import REPORTS_FOLDER


def save_reports(df, overall_performance, ai_report):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    # ========================================================
    # CSV REPORT
    # ========================================================

    csv_filename = (
        REPORTS_FOLDER /
        f"business_data_{timestamp}.csv"
    )

    temp_csv_filename = (
        csv_filename.with_suffix(".tmp")
    )

    try:

        df.to_csv(
            temp_csv_filename,
            index=False
        )

        os.replace(
            temp_csv_filename,
            csv_filename
        )

        logging.info(
            "CSV report saved successfully: %s",
            csv_filename
        )

    except Exception:

        logging.exception(
            "CSV report saving failed."
        )

        raise

    finally:

        if temp_csv_filename.exists():
            temp_csv_filename.unlink()


    # ========================================================
    # TXT REPORT
    # ========================================================

    txt_filename = (
        REPORTS_FOLDER /
        f"ai_analysis_{timestamp}.txt"
    )

    temp_txt_filename = (
        txt_filename.with_suffix(".tmp")
    )

    try:

        with open(
            temp_txt_filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(
                "AUTOMATED BUSINESS ANALYSIS REPORT\n"
            )

            file.write("=" * 60 + "\n\n")

            file.write(
                "OVERALL BUSINESS PERFORMANCE\n"
            )

            file.write(
                json.dumps(
                    overall_performance,
                    indent=4
                )
            )

            file.write("\n\n")

            file.write(
                "CATEGORY-LEVEL BUSINESS DATA\n"
            )

            file.write(
                df.to_string(index=False)
            )

            file.write("\n\n")

            file.write(
                "GEMINI AI BUSINESS ANALYSIS\n"
            )

            file.write("=" * 60 + "\n\n")

            if ai_report:

                file.write(ai_report)

            else:

                file.write(
                    "AI analysis unavailable."
                )

        os.replace(
            temp_txt_filename,
            txt_filename
        )

        logging.info(
            "TXT report saved successfully: %s",
            txt_filename
        )

    except Exception:

        logging.exception(
            "TXT report saving failed."
        )

        raise

    finally:

        if temp_txt_filename.exists():
            temp_txt_filename.unlink()
