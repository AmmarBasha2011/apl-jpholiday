"""مولّد تلقائياً — مكتبة jpholiday لـ APL.

مكتبة jpholiday للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jpholiday، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JPHOLIDAY_FUNCS = {
    "جفوليدي_استثناء_JP_هوليدي_استثناء": "jpholiday.exception.JPHolidayException",
    "جفوليدي_استثناء_JP_هوليدي_نوع_خطأ": "jpholiday.exception.JPHolidayTypeError",
    "جفوليدي_تشيكير_استرونومي_جد_يكوينوكس_سولستيك": "jpholiday.checker.astronomy.find_equinox_solstice",
    "جفوليدي_تشيكير_استرونومي_جوليان_سينتوريس_سينك_ج_2000": "jpholiday.checker.astronomy.julian_centuries_since_j2000",
    "جفوليدي_تشيكير_استرونومي_جوليان_يوم": "jpholiday.checker.astronomy.julian_day",
    "جفوليدي_تشيكير_استرونومي_جوليان_يوم_إلى_تاريخ_ووقت": "jpholiday.checker.astronomy.julian_day_to_datetime",
    "جفوليدي_تشيكير_استرونومي_سولار_انومالي": "jpholiday.checker.astronomy.solar_anomaly",
    "جفوليدي_تشيكير_استرونومي_سولار_متوسط_لونجيتود": "jpholiday.checker.astronomy.solar_mean_longitude",
    "جفوليدي_تشيكير_استرونومي_سولار_يكليبتيك_لونجيتود": "jpholiday.checker.astronomy.solar_ecliptic_longitude",
    "جفوليدي_تشيكير_استرونومي_سولار_يكليبتيك_لونجيتود_معدل": "jpholiday.checker.astronomy.solar_ecliptic_longitude_rate",
    "جفوليدي_تشيكير_استرونومي_كالكولات_اوتومن_يكوينوكس": "jpholiday.checker.astronomy.calculate_autumn_equinox",
    "جفوليدي_تشيكير_استرونومي_كالكولات_فيرنال_يكوينوكس": "jpholiday.checker.astronomy.calculate_vernal_equinox",
    "جفوليدي_تشيكير_استرونومي_نورماليز_انجل": "jpholiday.checker.astronomy.normalize_angle",
    "جفوليدي_تشيكير_استرونومي_يرث_وربيت_يكسينتريسيتي": "jpholiday.checker.astronomy.earth_orbit_eccentricity",
    "جفوليدي_تشيكير_استرونومي_يكواتيون_من_سينتير": "jpholiday.checker.astronomy.equation_of_center",
    "جفوليدي_تشيكير_تشيكير_ادولت_يوم_تشيكير": "jpholiday.checker.checker.AdultDayChecker",
    "جفوليدي_تشيكير_تشيكير_ادولت_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.AdultDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_ادولت_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.AdultDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_اوتومن_يكوينوكس_يوم_تشيكير": "jpholiday.checker.checker.AutumnEquinoxDayChecker",
    "جفوليدي_تشيكير_تشيكير_اوتومن_يكوينوكس_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.AutumnEquinoxDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_اوتومن_يكوينوكس_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.AutumnEquinoxDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_ترانسفير_هوليدي_تشيكير": "jpholiday.checker.checker.TransferHolidayChecker",
    "جفوليدي_تشيكير_تشيكير_ترانسفير_هوليدي_تشيكير_هل_هوليدي": "jpholiday.checker.checker.TransferHolidayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_ترانسفير_هوليدي_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.TransferHolidayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_تشيلدرينس_يوم_تشيكير": "jpholiday.checker.checker.ChildrensDayChecker",
    "جفوليدي_تشيكير_تشيكير_تشيلدرينس_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ChildrensDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_تشيلدرينس_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ChildrensDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_جديد_سنة_تشيكير": "jpholiday.checker.checker.NewYearChecker",
    "جفوليدي_تشيكير_تشيكير_جديد_سنة_تشيكير_هل_هوليدي": "jpholiday.checker.checker.NewYearChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_جديد_سنة_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.NewYearChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_جرينيري_يوم_تشيكير": "jpholiday.checker.checker.GreeneryDayChecker",
    "جفوليدي_تشيكير_تشيكير_جرينيري_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.GreeneryDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_جرينيري_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.GreeneryDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_ريسبيكت_فور_ث_اجيد_يوم_تشيكير": "jpholiday.checker.checker.RespectForTheAgedDayChecker",
    "جفوليدي_تشيكير_تشيكير_ريسبيكت_فور_ث_اجيد_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.RespectForTheAgedDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_ريسبيكت_فور_ث_اجيد_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.RespectForTheAgedDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_سبورتس_يوم_تشيكير": "jpholiday.checker.checker.SportsDayChecker",
    "جفوليدي_تشيكير_تشيكير_سبورتس_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.SportsDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_سبورتس_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.SportsDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_سي_يوم_تشيكير": "jpholiday.checker.checker.SeaDayChecker",
    "جفوليدي_تشيكير_تشيكير_سي_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.SeaDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_سي_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.SeaDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_شوا_يوم_تشيكير": "jpholiday.checker.checker.ShowaDayChecker",
    "جفوليدي_تشيكير_تشيكير_شوا_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ShowaDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_شوا_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ShowaDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_فاونداتيون_يوم_تشيكير": "jpholiday.checker.checker.FoundationDayChecker",
    "جفوليدي_تشيكير_تشيكير_فاونداتيون_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.FoundationDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_فاونداتيون_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.FoundationDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_فيرنال_يكوينوكس_يوم_تشيكير": "jpholiday.checker.checker.VernalEquinoxDayChecker",
    "جفوليدي_تشيكير_تشيكير_فيرنال_يكوينوكس_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.VernalEquinoxDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_فيرنال_يكوينوكس_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.VernalEquinoxDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_كولتور_يوم_تشيكير": "jpholiday.checker.checker.CultureDayChecker",
    "جفوليدي_تشيكير_تشيكير_كولتور_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.CultureDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_كولتور_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.CultureDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_كونستيتوتيون_ميموريال_يوم_تشيكير": "jpholiday.checker.checker.ConstitutionMemorialDayChecker",
    "جفوليدي_تشيكير_تشيكير_كونستيتوتيون_ميموريال_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ConstitutionMemorialDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_كونستيتوتيون_ميموريال_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ConstitutionMemorialDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_لابور_ثانكسجيفينج_يوم_تشيكير": "jpholiday.checker.checker.LaborThanksgivingDayChecker",
    "جفوليدي_تشيكير_تشيكير_لابور_ثانكسجيفينج_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.LaborThanksgivingDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_لابور_ثانكسجيفينج_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.LaborThanksgivingDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_ماونتين_يوم_تشيكير": "jpholiday.checker.checker.MountainDayChecker",
    "جفوليدي_تشيكير_تشيكير_ماونتين_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.MountainDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_ماونتين_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.MountainDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_ناتيونال_هوليدي_تشيكير": "jpholiday.checker.checker.NationalHolidayChecker",
    "جفوليدي_تشيكير_تشيكير_ناتيونال_هوليدي_تشيكير_هل_هوليدي": "jpholiday.checker.checker.NationalHolidayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_ناتيونال_هوليدي_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.NationalHolidayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_هيلث_اند_سبورتس_يوم_تشيكير": "jpholiday.checker.checker.HealthAndSportsDayChecker",
    "جفوليدي_تشيكير_تشيكير_هيلث_اند_سبورتس_يوم_تشيكير_هل_هوليدي": "jpholiday.checker.checker.HealthAndSportsDayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_هيلث_اند_سبورتس_يوم_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.HealthAndSportsDayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1959_تشيكير": "jpholiday.checker.checker.ExtraHoliday1959Checker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1959_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday1959Checker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1959_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday1959Checker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1989_تشيكير": "jpholiday.checker.checker.ExtraHoliday1989Checker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1989_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday1989Checker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1989_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday1989Checker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1990_تشيكير": "jpholiday.checker.checker.ExtraHoliday1990Checker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1990_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday1990Checker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1990_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday1990Checker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1993_تشيكير": "jpholiday.checker.checker.ExtraHoliday1993Checker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1993_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday1993Checker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_1993_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday1993Checker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_مي_تشيكير": "jpholiday.checker.checker.ExtraHoliday2019MayChecker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_مي_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday2019MayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_مي_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday2019MayChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_وكت_تشيكير": "jpholiday.checker.checker.ExtraHoliday2019OctChecker",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_وكت_تشيكير_هل_هوليدي": "jpholiday.checker.checker.ExtraHoliday2019OctChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يكسترا_هوليدي_2019_وكت_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.ExtraHoliday2019OctChecker.holiday_name",
    "جفوليدي_تشيكير_تشيكير_يمبيرورس_بيرثدي_تشيكير": "jpholiday.checker.checker.EmperorsBirthdayChecker",
    "جفوليدي_تشيكير_تشيكير_يمبيرورس_بيرثدي_تشيكير_هل_هوليدي": "jpholiday.checker.checker.EmperorsBirthdayChecker.is_holiday",
    "جفوليدي_تشيكير_تشيكير_يمبيرورس_بيرثدي_تشيكير_هوليدي_اسم": "jpholiday.checker.checker.EmperorsBirthdayChecker.holiday_name",
    "جفوليدي_تشيكير_ينتيرفاك_هوليدي_تشيكير_ينتيرفاك": "jpholiday.checker.interface.HolidayCheckerInterface",
    "جفوليدي_تشيكير_ينتيرفاك_هوليدي_تشيكير_ينتيرفاك_هل_هوليدي": "jpholiday.checker.interface.HolidayCheckerInterface.is_holiday",
    "جفوليدي_تشيكير_ينتيرفاك_هوليدي_تشيكير_ينتيرفاك_هوليدي_اسم": "jpholiday.checker.interface.HolidayCheckerInterface.holiday_name",
    "جفوليدي_تشيكير_ينتيرفاك_وريجينال_هوليدي_تشيكير_ينتيرفاك": "jpholiday.checker.interface.OriginalHolidayCheckerInterface",
    "جفوليدي_جفوليدي_JP_هوليدي": "jpholiday.jpholiday.JPHoliday",
    "جفوليدي_جفوليدي_JP_هوليدي_بيتوين": "jpholiday.jpholiday.JPHoliday.between",
    "جفوليدي_جفوليدي_JP_هوليدي_تكرار_بيتوين": "jpholiday.jpholiday.JPHoliday.iter_between",
    "جفوليدي_جفوليدي_JP_هوليدي_تكرار_سنة_هوليديس": "jpholiday.jpholiday.JPHoliday.iter_year_holidays",
    "جفوليدي_جفوليدي_JP_هوليدي_تكرار_شهر_هوليديس": "jpholiday.jpholiday.JPHoliday.iter_month_holidays",
    "جفوليدي_جفوليدي_JP_هوليدي_ريجيستير": "jpholiday.jpholiday.JPHoliday.register",
    "جفوليدي_جفوليدي_JP_هوليدي_سنة_هوليديس": "jpholiday.jpholiday.JPHoliday.year_holidays",
    "جفوليدي_جفوليدي_JP_هوليدي_شهر_هوليديس": "jpholiday.jpholiday.JPHoliday.month_holidays",
    "جفوليدي_جفوليدي_JP_هوليدي_هل_هوليدي": "jpholiday.jpholiday.JPHoliday.is_holiday",
    "جفوليدي_جفوليدي_JP_هوليدي_هوليديس": "jpholiday.jpholiday.JPHoliday.holidays",
    "جفوليدي_جفوليدي_JP_هوليدي_ونريجيستير": "jpholiday.jpholiday.JPHoliday.unregister",
    "جفوليدي_ذاكرة_مؤقتة_ين_ميموري_هوليدي_ين_ميموري_ذاكرة_مؤقتة": "jpholiday.cache.in_memory.HolidayInMemoryCache",
    "جفوليدي_ذاكرة_مؤقتة_ين_ميموري_هوليدي_ين_ميموري_ذاكرة_مؤقتة_احذف": "jpholiday.cache.in_memory.HolidayInMemoryCache.delete",
    "جفوليدي_ذاكرة_مؤقتة_ين_ميموري_هوليدي_ين_ميموري_ذاكرة_مؤقتة_امسح": "jpholiday.cache.in_memory.HolidayInMemoryCache.clear",
    "جفوليدي_ذاكرة_مؤقتة_ين_ميموري_هوليدي_ين_ميموري_ذاكرة_مؤقتة_جلب": "jpholiday.cache.in_memory.HolidayInMemoryCache.get",
    "جفوليدي_ذاكرة_مؤقتة_ين_ميموري_هوليدي_ين_ميموري_ذاكرة_مؤقتة_ضبط": "jpholiday.cache.in_memory.HolidayInMemoryCache.set",
    "جفوليدي_ذاكرة_مؤقتة_ينتيرفاك_هوليدي_ذاكرة_مؤقتة_ينتيرفاك": "jpholiday.cache.interface.HolidayCacheInterface",
    "جفوليدي_ذاكرة_مؤقتة_ينتيرفاك_هوليدي_ذاكرة_مؤقتة_ينتيرفاك_احذف": "jpholiday.cache.interface.HolidayCacheInterface.delete",
    "جفوليدي_ذاكرة_مؤقتة_ينتيرفاك_هوليدي_ذاكرة_مؤقتة_ينتيرفاك_امسح": "jpholiday.cache.interface.HolidayCacheInterface.clear",
    "جفوليدي_ذاكرة_مؤقتة_ينتيرفاك_هوليدي_ذاكرة_مؤقتة_ينتيرفاك_جلب": "jpholiday.cache.interface.HolidayCacheInterface.get",
    "جفوليدي_ذاكرة_مؤقتة_ينتيرفاك_هوليدي_ذاكرة_مؤقتة_ينتيرفاك_ضبط": "jpholiday.cache.interface.HolidayCacheInterface.set",
    "جفوليدي_ريجيستري_ريجيستري_هوليدي_تشيكير_ريجيستري": "jpholiday.registry.registry.HolidayCheckerRegistry",
    "جفوليدي_ريجيستري_ريجيستري_هوليدي_تشيكير_ريجيستري_تشيكيرس": "jpholiday.registry.registry.HolidayCheckerRegistry.checkers",
    "جفوليدي_ريجيستري_ريجيستري_هوليدي_تشيكير_ريجيستري_ريجيستير": "jpholiday.registry.registry.HolidayCheckerRegistry.register",
    "جفوليدي_ريجيستري_ريجيستري_هوليدي_تشيكير_ريجيستري_ونريجيستير": "jpholiday.registry.registry.HolidayCheckerRegistry.unregister",
    "جفوليدي_ريجيستري_ينتيرفاك_تشيكير_ريجيستري_ينتيرفاك": "jpholiday.registry.interface.CheckerRegistryInterface",
    "جفوليدي_ريجيستري_ينتيرفاك_تشيكير_ريجيستري_ينتيرفاك_تشيكيرس": "jpholiday.registry.interface.CheckerRegistryInterface.checkers",
    "جفوليدي_ريجيستري_ينتيرفاك_تشيكير_ريجيستري_ينتيرفاك_ريجيستير": "jpholiday.registry.interface.CheckerRegistryInterface.register",
    "جفوليدي_ريجيستري_ينتيرفاك_تشيكير_ريجيستري_ينتيرفاك_ونريجيستير": "jpholiday.registry.interface.CheckerRegistryInterface.unregister",
    "جفوليدي_فونكتيونس_بيتوين": "jpholiday.functions.between",
    "جفوليدي_فونكتيونس_ريجيستير": "jpholiday.functions.register",
    "جفوليدي_فونكتيونس_سنة_هوليديس": "jpholiday.functions.year_holidays",
    "جفوليدي_فونكتيونس_شهر_هوليديس": "jpholiday.functions.month_holidays",
    "جفوليدي_فونكتيونس_هل_هوليدي": "jpholiday.functions.is_holiday",
    "جفوليدي_فونكتيونس_هل_هوليدي_اسم": "jpholiday.functions.is_holiday_name",
    "جفوليدي_فونكتيونس_ونريجيستير": "jpholiday.functions.unregister",
    "جفوليدي_موديل_هوليدي_هوليدي": "jpholiday.model.holiday.Holiday",
    "جفوليدي_موديل_هوليدي_هوليدي_إلى_صف": "jpholiday.model.holiday.Holiday.to_tuple",
}

JPHOLIDAY_CONSTS = {
    "جفوليدي_تشيكير_استرونومي_DAYS_PER_جوليان_سينتوري": "jpholiday.checker.astronomy.DAYS_PER_JULIAN_CENTURY",
    "جفوليدي_تشيكير_استرونومي_J2000": "jpholiday.checker.astronomy.J2000",
    "جفوليدي_تشيكير_استرونومي_ديجريس_TO_راديانس": "jpholiday.checker.astronomy.DEGREES_TO_RADIANS",
}

IMPORT_MODULES = ['jpholiday', 'jpholiday.cache.in_memory', 'jpholiday.cache.interface', 'jpholiday.checker.astronomy', 'jpholiday.checker.checker', 'jpholiday.checker.interface', 'jpholiday.exception', 'jpholiday.functions', 'jpholiday.jpholiday', 'jpholiday.model.holiday', 'jpholiday.registry.interface', 'jpholiday.registry.registry']
IMPORT_CHECK = r"(?<![\w.])(?:jpholiday)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JPHOLIDAY_HELP = [
    "# jpholiday - مكتبة jpholiday للغة APL",
]

_JPHOLIDAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jpholiday_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JPHOLIDAY_CONSTS:
        return JPHOLIDAY_CONSTS[word]
    if word in JPHOLIDAY_FUNCS:
        return JPHOLIDAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JPHOLIDAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JPHOLIDAY_TOKEN.sub(_jpholiday_replace, text)
