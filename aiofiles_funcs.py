"""مولّد تلقائياً — مكتبة aiofiles لـ APL.

ملفات غير متزامنة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aiofiles، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIOFILES_FUNCS = {
    "ايو_فايلز_أساس_اسينك_أساس": "aiofiles.base.AsyncBase",
    "ايو_فايلز_أساس_اسينك_ينديريكت_أساس": "aiofiles.base.AsyncIndirectBase",
    "ايو_فايلز_أساس_وراب": "aiofiles.base.wrap",
    "ايو_فايلز_أساس_يوفيليس_كونتيكست_ماناجير": "aiofiles.base.AiofilesContextManager",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_تيمبوراري_ديريكتوري": "aiofiles.tempfile.temptypes.AsyncTemporaryDirectory",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_تيمبوراري_ديريكتوري_أغلق": "aiofiles.tempfile.temptypes.AsyncTemporaryDirectory.close",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_تيمبوراري_ديريكتوري_كلينوب": "aiofiles.tempfile.temptypes.AsyncTemporaryDirectory.cleanup",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_أغلق": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.close",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_ابحث": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.seek",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_اقرأ": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.read",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_اكتب": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.write",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_ترونكات": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.truncate",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_تيل": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.tell",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_رولوفير": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.rollover",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_ريدلين": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.readline",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_ريدلينيس": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.readlines",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_فلوش": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.flush",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_فيلينو": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.fileno",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_وريتيلينيس": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.writelines",
    "ايو_فايلز_تيمبفيل_تيمبتيبيس_اسينك_سبوليد_تيمبوراري_ملف_يساتي": "aiofiles.tempfile.temptypes.AsyncSpooledTemporaryFile.isatty",
    "ايو_فايلز_تيمبفيل_تيمبوراري_ديريكتوري": "aiofiles.tempfile.TemporaryDirectory",
    "ايو_فايلز_تيمبفيل_تيمبوراري_ملف": "aiofiles.tempfile.TemporaryFile",
    "ايو_فايلز_تيمبفيل_سبوليد_تيمبوراري_ملف": "aiofiles.tempfile.SpooledTemporaryFile",
    "ايو_فايلز_تيمبفيل_ناميد_تيمبوراري_ملف": "aiofiles.tempfile.NamedTemporaryFile",
    "ايو_فايلز_تيمبفيل_وراب": "aiofiles.tempfile.wrap",
    "ايو_فايلز_تيمبفيل_يوفيليس_كونتيكست_ماناجير_تيمب_دير": "aiofiles.tempfile.AiofilesContextManagerTempDir",
    "ايو_فايلز_ثريدبول_افتح": "aiofiles.threadpool.open",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس": "aiofiles.threadpool.binary.AsyncBufferedIOBase",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_أغلق": "aiofiles.threadpool.binary.AsyncBufferedIOBase.close",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ابحث": "aiofiles.threadpool.binary.AsyncBufferedIOBase.seek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_اقرأ": "aiofiles.threadpool.binary.AsyncBufferedIOBase.read",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_اقرأ_1": "aiofiles.threadpool.binary.AsyncBufferedIOBase.read1",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_اكتب": "aiofiles.threadpool.binary.AsyncBufferedIOBase.write",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ترونكات": "aiofiles.threadpool.binary.AsyncBufferedIOBase.truncate",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_تيل": "aiofiles.threadpool.binary.AsyncBufferedIOBase.tell",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ديتاتش": "aiofiles.threadpool.binary.AsyncBufferedIOBase.detach",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ريدابل": "aiofiles.threadpool.binary.AsyncBufferedIOBase.readable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ريدلين": "aiofiles.threadpool.binary.AsyncBufferedIOBase.readline",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ريدلينيس": "aiofiles.threadpool.binary.AsyncBufferedIOBase.readlines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_ريدينتو": "aiofiles.threadpool.binary.AsyncBufferedIOBase.readinto",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_سيكابل": "aiofiles.threadpool.binary.AsyncBufferedIOBase.seekable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_فلوش": "aiofiles.threadpool.binary.AsyncBufferedIOBase.flush",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_فيلينو": "aiofiles.threadpool.binary.AsyncBufferedIOBase.fileno",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_وريتابل": "aiofiles.threadpool.binary.AsyncBufferedIOBase.writable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_وريتيلينيس": "aiofiles.threadpool.binary.AsyncBufferedIOBase.writelines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_IO_أساس_يساتي": "aiofiles.threadpool.binary.AsyncBufferedIOBase.isatty",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_ريدير": "aiofiles.threadpool.binary.AsyncBufferedReader",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_بوفيريد_ريدير_اطّلع": "aiofiles.threadpool.binary.AsyncBufferedReader.peek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO": "aiofiles.threadpool.binary.AsyncFileIO",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_أغلق": "aiofiles.threadpool.binary.AsyncFileIO.close",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ابحث": "aiofiles.threadpool.binary.AsyncFileIO.seek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_اقرأ": "aiofiles.threadpool.binary.AsyncFileIO.read",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_اكتب": "aiofiles.threadpool.binary.AsyncFileIO.write",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ترونكات": "aiofiles.threadpool.binary.AsyncFileIO.truncate",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_تيل": "aiofiles.threadpool.binary.AsyncFileIO.tell",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ريدابل": "aiofiles.threadpool.binary.AsyncFileIO.readable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ريدال": "aiofiles.threadpool.binary.AsyncFileIO.readall",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ريدلين": "aiofiles.threadpool.binary.AsyncFileIO.readline",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ريدلينيس": "aiofiles.threadpool.binary.AsyncFileIO.readlines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_ريدينتو": "aiofiles.threadpool.binary.AsyncFileIO.readinto",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_سيكابل": "aiofiles.threadpool.binary.AsyncFileIO.seekable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_فلوش": "aiofiles.threadpool.binary.AsyncFileIO.flush",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_فيلينو": "aiofiles.threadpool.binary.AsyncFileIO.fileno",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_وريتابل": "aiofiles.threadpool.binary.AsyncFileIO.writable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_وريتيلينيس": "aiofiles.threadpool.binary.AsyncFileIO.writelines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ملف_IO_يساتي": "aiofiles.threadpool.binary.AsyncFileIO.isatty",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_أغلق": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.close",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ابحث": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.seek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_اقرأ": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.read",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_اقرأ_1": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.read1",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_اكتب": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.write",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ترونكات": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.truncate",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_تيل": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.tell",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ديتاتش": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.detach",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ريدابل": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.readable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ريدلين": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.readline",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ريدلينيس": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.readlines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_ريدينتو": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.readinto",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_سيكابل": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.seekable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_فلوش": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.flush",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_فيلينو": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.fileno",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_وريتابل": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.writable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_وريتيلينيس": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.writelines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_IO_أساس_يساتي": "aiofiles.threadpool.binary.AsyncIndirectBufferedIOBase.isatty",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_ريدير": "aiofiles.threadpool.binary.AsyncIndirectBufferedReader",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_بوفيريد_ريدير_اطّلع": "aiofiles.threadpool.binary.AsyncIndirectBufferedReader.peek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO": "aiofiles.threadpool.binary.AsyncIndirectFileIO",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_أغلق": "aiofiles.threadpool.binary.AsyncIndirectFileIO.close",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ابحث": "aiofiles.threadpool.binary.AsyncIndirectFileIO.seek",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_اقرأ": "aiofiles.threadpool.binary.AsyncIndirectFileIO.read",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_اكتب": "aiofiles.threadpool.binary.AsyncIndirectFileIO.write",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ترونكات": "aiofiles.threadpool.binary.AsyncIndirectFileIO.truncate",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_تيل": "aiofiles.threadpool.binary.AsyncIndirectFileIO.tell",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ريدابل": "aiofiles.threadpool.binary.AsyncIndirectFileIO.readable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ريدال": "aiofiles.threadpool.binary.AsyncIndirectFileIO.readall",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ريدلين": "aiofiles.threadpool.binary.AsyncIndirectFileIO.readline",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ريدلينيس": "aiofiles.threadpool.binary.AsyncIndirectFileIO.readlines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_ريدينتو": "aiofiles.threadpool.binary.AsyncIndirectFileIO.readinto",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_سيكابل": "aiofiles.threadpool.binary.AsyncIndirectFileIO.seekable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_فلوش": "aiofiles.threadpool.binary.AsyncIndirectFileIO.flush",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_فيلينو": "aiofiles.threadpool.binary.AsyncIndirectFileIO.fileno",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_وريتابل": "aiofiles.threadpool.binary.AsyncIndirectFileIO.writable",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_وريتيلينيس": "aiofiles.threadpool.binary.AsyncIndirectFileIO.writelines",
    "ايو_فايلز_ثريدبول_بيناري_اسينك_ينديريكت_ملف_IO_يساتي": "aiofiles.threadpool.binary.AsyncIndirectFileIO.isatty",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف": "aiofiles.threadpool.text.AsyncTextIOWrapper",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_أغلق": "aiofiles.threadpool.text.AsyncTextIOWrapper.close",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ابحث": "aiofiles.threadpool.text.AsyncTextIOWrapper.seek",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_اقرأ": "aiofiles.threadpool.text.AsyncTextIOWrapper.read",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_اكتب": "aiofiles.threadpool.text.AsyncTextIOWrapper.write",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ترونكات": "aiofiles.threadpool.text.AsyncTextIOWrapper.truncate",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_تيل": "aiofiles.threadpool.text.AsyncTextIOWrapper.tell",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ديتاتش": "aiofiles.threadpool.text.AsyncTextIOWrapper.detach",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ريدابل": "aiofiles.threadpool.text.AsyncTextIOWrapper.readable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ريدلين": "aiofiles.threadpool.text.AsyncTextIOWrapper.readline",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_ريدلينيس": "aiofiles.threadpool.text.AsyncTextIOWrapper.readlines",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_سيكابل": "aiofiles.threadpool.text.AsyncTextIOWrapper.seekable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_فلوش": "aiofiles.threadpool.text.AsyncTextIOWrapper.flush",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_فيلينو": "aiofiles.threadpool.text.AsyncTextIOWrapper.fileno",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_وريتابل": "aiofiles.threadpool.text.AsyncTextIOWrapper.writable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_وريتيلينيس": "aiofiles.threadpool.text.AsyncTextIOWrapper.writelines",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_IO_غلاف_يساتي": "aiofiles.threadpool.text.AsyncTextIOWrapper.isatty",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_أغلق": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.close",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ابحث": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.seek",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_اقرأ": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.read",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_اكتب": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.write",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ترونكات": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.truncate",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_تيل": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.tell",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ديتاتش": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.detach",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ريدابل": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.readable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ريدلين": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.readline",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_ريدلينيس": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.readlines",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_سيكابل": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.seekable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_فلوش": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.flush",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_فيلينو": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.fileno",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_وريتابل": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.writable",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_وريتيلينيس": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.writelines",
    "ايو_فايلز_ثريدبول_نص_اسينك_نص_ينديريكت_IO_غلاف_يساتي": "aiofiles.threadpool.text.AsyncTextIndirectIOWrapper.isatty",
    "ايو_فايلز_ثريدبول_وتيلس_بروكسي_بروبيرتي_ديريكتلي": "aiofiles.threadpool.utils.proxy_property_directly",
    "ايو_فايلز_ثريدبول_وتيلس_بروكسي_ميثود_ديريكتلي": "aiofiles.threadpool.utils.proxy_method_directly",
    "ايو_فايلز_ثريدبول_وتيلس_ديليجات_إلى_يكسيكوتور": "aiofiles.threadpool.utils.delegate_to_executor",
    "ايو_فايلز_ثريدبول_وتيلس_كوند_ديليجات_إلى_يكسيكوتور": "aiofiles.threadpool.utils.cond_delegate_to_executor",
    "ايو_فايلز_ثريدبول_وراب": "aiofiles.threadpool.wrap",
}

AIOFILES_CONSTS = {
}

IMPORT_MODULES = ['aiofiles', 'aiofiles.base', 'aiofiles.tempfile', 'aiofiles.tempfile.temptypes', 'aiofiles.threadpool', 'aiofiles.threadpool.binary', 'aiofiles.threadpool.text', 'aiofiles.threadpool.utils']
IMPORT_CHECK = r"(?<![\w.])(?:aiofiles)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIOFILES_HELP = [
    "# aiofiles - ملفات غير متزامنة",
]

_AIOFILES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aiofiles_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIOFILES_CONSTS:
        return AIOFILES_CONSTS[word]
    if word in AIOFILES_FUNCS:
        return AIOFILES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIOFILES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIOFILES_TOKEN.sub(_aiofiles_replace, text)
