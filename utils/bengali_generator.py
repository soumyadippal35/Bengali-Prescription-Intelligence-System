def to_bengali_number(value):

    translation = str.maketrans(
        "0123456789",
        "০১২৩৪৫৬৭৮৯"
    )

    return str(value).translate(translation)


def generate_bengali_output(data):

    medicine = data.get("medicine")
    strength = data.get("strength")
    dosage = data.get("dosage")
    duration = data.get("duration")

    output = []

    output.append(
        "## 🩺 প্রেসক্রিপশনের সহজ বাংলা ব্যাখ্যা"
    )

    # Medicine
    if medicine:

        medicine_text = medicine

        if strength:
            medicine_text += f" {strength}"

        output.append(
            f"### 💊 ওষুধ: {medicine_text}"
        )

    else:

        output.append(
            "### 💊 ওষুধের নাম নিশ্চিতভাবে শনাক্ত করা যায়নি"
        )

    # Dosage
    output.append("### ⏰ খাওয়ার সময়")

    if dosage:

        morning = to_bengali_number(
            dosage["morning"]
        )

        afternoon = to_bengali_number(
            dosage["afternoon"]
        )

        night = to_bengali_number(
            dosage["night"]
        )

        output.append(
            f"🌅 সকাল: **{morning} টি**"
        )

        output.append(
            f"☀️ দুপুর: **{afternoon} টি**"
        )

        output.append(
            f"🌙 রাত: **{night} টি**"
        )

        output.append("")

        if (
            dosage["morning"] == "1"
            and dosage["afternoon"] == "0"
            and dosage["night"] == "1"
        ):

            output.append(
                "**সহজভাবে:** সকালে ১টি এবং রাতে ১টি "
                "খাওয়ার নির্দেশ শনাক্ত করা হয়েছে।"
            )

        elif (
            dosage["morning"] == "1"
            and dosage["afternoon"] == "1"
            and dosage["night"] == "1"
        ):

            output.append(
                "**সহজভাবে:** সকালে ১টি, দুপুরে ১টি "
                "এবং রাতে ১টি খাওয়ার নির্দেশ শনাক্ত "
                "করা হয়েছে।"
            )

        else:

            output.append(
                "**সহজভাবে:** উপরের সময়সূচি অনুযায়ী "
                "ওষুধ খাওয়ার নির্দেশ শনাক্ত করা হয়েছে।"
            )

    else:

        output.append(
            "⚠️ খাওয়ার সময়/মাত্রা শনাক্ত করা যায়নি।"
        )

    # Duration
    output.append("### 📅 সময়কাল")

    if duration:

        output.append(
            f"**{to_bengali_number(duration)} দিন**"
        )

    else:

        output.append(
            "⚠️ সময়কাল শনাক্ত করা যায়নি।"
        )

    output.append("---")

    output.append(
        "⚠️ **সতর্কতা:** এটি BPIS-এর স্বয়ংক্রিয় "
        "ব্যাখ্যা। প্রেসক্রিপশনের লেখা ভুলভাবে পড়া "
        "হতে পারে। কোনো ওষুধ খাওয়া বা পরিবর্তন করার "
        "আগে ডাক্তার বা নিবন্ধিত ফার্মাসিস্টের সঙ্গে "
        "যাচাই করুন।"
    )

    return "\n\n".join(output)