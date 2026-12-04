"""مولّد تلقائياً — مكتبة chronos_forecasting لـ APL.

مكتبة chronos للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية chronos، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CHRONOS_FORECASTING_FUNCS = {
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين": "chronos.base.BaseChronosPipeline",
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت": "chronos.base.BaseChronosPipeline.predict",
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_دف": "chronos.base.BaseChronosPipeline.predict_df",
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_فيف": "chronos.base.BaseChronosPipeline.predict_fev",
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_كوانتيليس": "chronos.base.BaseChronosPipeline.predict_quantiles",
    "تشرونوس_أساس_أساس_تشرونوس_بيبيلين_فروم_بريترينيد": "chronos.base.BaseChronosPipeline.from_pretrained",
    "تشرونوس_أساس_بيبيلين_ريجيستري": "chronos.base.PipelineRegistry",
    "تشرونوس_أساس_فوريكاست_نوع": "chronos.base.ForecastType",
    "تشرونوس_بوتو_وتيلس_دونلود_موديل_فيليس_فروم_س_3": "chronos.boto_utils.download_model_files_from_s3",
    "تشرونوس_بوتو_وتيلس_دونلود_موديل_فيليس_فروم_كلاودفرونت": "chronos.boto_utils.download_model_files_from_cloudfront",
    "تشرونوس_بوتو_وتيلس_ذاكرة_مؤقتة_موديل_فروم_س_3": "chronos.boto_utils.cache_model_from_s3",
    "تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_فوريكاستينج_إعداد": "chronos.chronos2.config.Chronos2ForecastingConfig",
    "تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_فوريكاستينج_إعداد_يديتابل_فيلدس": "chronos.chronos2.config.Chronos2ForecastingConfig.editable_fields",
    "تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_كور_إعداد": "chronos.chronos2.config.Chronos2CoreConfig",
    "تشرونوس_تشرونوس_2_بريبروسيس_بريباريد_ينبوت": "chronos.chronos2.preprocess.PreparedInput",
    "تشرونوس_تشرونوس_2_بريبروسيس_فروم_بيانات_فرام": "chronos.chronos2.preprocess.from_data_frame",
    "تشرونوس_تشرونوس_2_بريبروسيس_فروم_تينسور": "chronos.chronos2.preprocess.from_tensor",
    "تشرونوس_تشرونوس_2_بريبروسيس_فروم_قائمة_من_تينسورس": "chronos.chronos2.preprocess.from_list_of_tensors",
    "تشرونوس_تشرونوس_2_بريبروسيس_فروم_قائمة_من_ديكتس": "chronos.chronos2.preprocess.from_list_of_dicts",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين": "chronos.chronos2.pipeline.Chronos2Pipeline",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت": "chronos.chronos2.pipeline.Chronos2Pipeline.predict",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_دف": "chronos.chronos2.pipeline.Chronos2Pipeline.predict_df",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_فيف": "chronos.chronos2.pipeline.Chronos2Pipeline.predict_fev",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_كوانتيليس": "chronos.chronos2.pipeline.Chronos2Pipeline.predict_quantiles",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_ساف_بريترينيد": "chronos.chronos2.pipeline.Chronos2Pipeline.save_pretrained",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_فروم_بريترينيد": "chronos.chronos2.pipeline.Chronos2Pipeline.from_pretrained",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_فيت": "chronos.chronos2.pipeline.Chronos2Pipeline.fit",
    "تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_يمبيد": "chronos.chronos2.pipeline.Chronos2Pipeline.embed",
    "تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير": "chronos.chronos2.trainer.Chronos2Trainer",
    "تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير_جلب_ترين_داتالودير": "chronos.chronos2.trainer.Chronos2Trainer.get_train_dataloader",
    "تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير_جلب_يفال_داتالودير": "chronos.chronos2.trainer.Chronos2Trainer.get_eval_dataloader",
    "تشرونوس_تشرونوس_2_ترينير_سيد_وركير": "chronos.chronos2.trainer.seed_worker",
    "تشرونوس_تشرونوس_2_ترينير_يفالوات_اند_ساف_فينال_ستيب_رد_نداء": "chronos.chronos2.trainer.EvaluateAndSaveFinalStepCallback",
    "تشرونوس_تشرونوس_2_ترينير_يفالوات_اند_ساف_فينال_ستيب_رد_نداء_عند_ستيب_نهاية": "chronos.chronos2.trainer.EvaluateAndSaveFinalStepCallback.on_step_end",
    "تشرونوس_تشرونوس_2_داتاسيت_تشرونوس_2_داتاسيت": "chronos.chronos2.dataset.Chronos2Dataset",
    "تشرونوس_تشرونوس_2_داتاسيت_تشرونوس_2_داتاسيت_كونفيرت_ينبوتس": "chronos.chronos2.dataset.Chronos2Dataset.convert_inputs",
    "تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط": "chronos.chronos2.dataset.DatasetMode",
    "تشرونوس_تشرونوس_2_داتاسيت_فاليدات_اند_بريبار_سينجل_قاموس_تاسك": "chronos.chronos2.dataset.validate_and_prepare_single_dict_task",
    "تشرونوس_تشرونوس_2_داتاسيت_فاليدات_بريباريد_ستشيما": "chronos.chronos2.dataset.validate_prepared_schema",
    "تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_تينسور_ينبوت_إلى_قائمة_من_ديكتس_ينبوت": "chronos.chronos2.dataset.convert_tensor_input_to_list_of_dicts_input",
    "تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_فيف_نافذة_إلى_قائمة_من_ديكتس_ينبوت": "chronos.chronos2.dataset.convert_fev_window_to_list_of_dicts_input",
    "تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_قائمة_من_تينسورس_ينبوت_إلى_قائمة_من_ديكتس_ينبوت": "chronos.chronos2.dataset.convert_list_of_tensors_input_to_list_of_dicts_input",
    "تشرونوس_تشرونوس_2_داتاسيت_يسار_حشو_اند_كات_2D": "chronos.chronos2.dataset.left_pad_and_cat_2D",
    "تشرونوس_تشرونوس_2_ليرس_MHA": "chronos.chronos2.layers.MHA",
    "تشرونوس_تشرونوس_2_ليرس_MHA_فوروارد": "chronos.chronos2.layers.MHA.forward",
    "تشرونوس_تشرونوس_2_ليرس_MLP": "chronos.chronos2.layers.MLP",
    "تشرونوس_تشرونوس_2_ليرس_MLP_فوروارد": "chronos.chronos2.layers.MLP.forward",
    "تشرونوس_تشرونوس_2_ليرس_اتينتيون_اوتبوت": "chronos.chronos2.layers.AttentionOutput",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج": "chronos.chronos2.layers.Chronos2RotaryEmbedding",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_ابلي_روتاري_بوس_يمب": "chronos.chronos2.layers.Chronos2RotaryEmbedding.apply_rotary_pos_emb",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_دوّر_هالف": "chronos.chronos2.layers.Chronos2RotaryEmbedding.rotate_half",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_فوروارد": "chronos.chronos2.layers.Chronos2RotaryEmbedding.forward",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_كومبوت_افتراضي_روب_باراميتيرس": "chronos.chronos2.layers.Chronos2RotaryEmbedding.compute_default_rope_parameters",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_لير_نورم": "chronos.chronos2.layers.Chronos2LayerNorm",
    "تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_لير_نورم_فوروارد": "chronos.chronos2.layers.Chronos2LayerNorm.forward",
    "تشرونوس_تشرونوس_2_ليرس_جمّع_سيلف_اتينتيون": "chronos.chronos2.layers.GroupSelfAttention",
    "تشرونوس_تشرونوس_2_ليرس_جمّع_سيلف_اتينتيون_فوروارد": "chronos.chronos2.layers.GroupSelfAttention.forward",
    "تشرونوس_تشرونوس_2_ليرس_ريسيدوال_بلوك": "chronos.chronos2.layers.ResidualBlock",
    "تشرونوس_تشرونوس_2_ليرس_ريسيدوال_بلوك_فوروارد": "chronos.chronos2.layers.ResidualBlock.forward",
    "تشرونوس_تشرونوس_2_ليرس_فيد_فوروارد": "chronos.chronos2.layers.FeedForward",
    "تشرونوس_تشرونوس_2_ليرس_فيد_فوروارد_فوروارد": "chronos.chronos2.layers.FeedForward.forward",
    "تشرونوس_تشرونوس_2_ليرس_وقت_سيلف_اتينتيون": "chronos.chronos2.layers.TimeSelfAttention",
    "تشرونوس_تشرونوس_2_ليرس_وقت_سيلف_اتينتيون_فوروارد": "chronos.chronos2.layers.TimeSelfAttention.forward",
    "تشرونوس_تشرونوس_2_ليرس_وقت_كروس_اتينتيون": "chronos.chronos2.layers.TimeCrossAttention",
    "تشرونوس_تشرونوس_2_ليرس_وقت_كروس_اتينتيون_فوروارد": "chronos.chronos2.layers.TimeCrossAttention.forward",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_اوتبوت": "chronos.chronos2.model.Chronos2Output",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل": "chronos.chronos2.model.Chronos2Model",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل_فوروارد": "chronos.chronos2.model.Chronos2Model.forward",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل_ينكود": "chronos.chronos2.model.Chronos2Model.encode",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير": "chronos.chronos2.model.Chronos2Encoder",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_اوتبوت": "chronos.chronos2.model.Chronos2EncoderOutput",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك": "chronos.chronos2.model.Chronos2EncoderBlock",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك_اوتبوت": "chronos.chronos2.model.Chronos2EncoderBlockOutput",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك_فوروارد": "chronos.chronos2.model.Chronos2EncoderBlock.forward",
    "تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_فوروارد": "chronos.chronos2.model.Chronos2Encoder.forward",
    "تشرونوس_تشرونوس_بولت_باتش": "chronos.chronos_bolt.Patch",
    "تشرونوس_تشرونوس_بولت_باتش_فوروارد": "chronos.chronos_bolt.Patch.forward",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_إعداد": "chronos.chronos_bolt.ChronosBoltConfig",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_اوتبوت": "chronos.chronos_bolt.ChronosBoltOutput",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين": "chronos.chronos_bolt.ChronosBoltPipeline",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_بريديكت": "chronos.chronos_bolt.ChronosBoltPipeline.predict",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_بريديكت_كوانتيليس": "chronos.chronos_bolt.ChronosBoltPipeline.predict_quantiles",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_فروم_بريترينيد": "chronos.chronos_bolt.ChronosBoltPipeline.from_pretrained",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_يمبيد": "chronos.chronos_bolt.ChronosBoltPipeline.embed",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج": "chronos.chronos_bolt.ChronosBoltModelForForecasting",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_ديكود": "chronos.chronos_bolt.ChronosBoltModelForForecasting.decode",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_فوروارد": "chronos.chronos_bolt.ChronosBoltModelForForecasting.forward",
    "تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_ينكود": "chronos.chronos_bolt.ChronosBoltModelForForecasting.encode",
    "تشرونوس_تشرونوس_بولت_ريسيدوال_بلوك": "chronos.chronos_bolt.ResidualBlock",
    "تشرونوس_تشرونوس_بولت_ريسيدوال_بلوك_فوروارد": "chronos.chronos_bolt.ResidualBlock.forward",
    "تشرونوس_تشرونوس_بولت_ينستانك_نورم": "chronos.chronos_bolt.InstanceNorm",
    "تشرونوس_تشرونوس_بولت_ينستانك_نورم_فوروارد": "chronos.chronos_bolt.InstanceNorm.forward",
    "تشرونوس_تشرونوس_بولت_ينستانك_نورم_ينفيرس": "chronos.chronos_bolt.InstanceNorm.inverse",
    "تشرونوس_تشرونوس_تشرونوس_إعداد": "chronos.chronos.ChronosConfig",
    "تشرونوس_تشرونوس_تشرونوس_إعداد_إنشاء_توكينيزير": "chronos.chronos.ChronosConfig.create_tokenizer",
    "تشرونوس_تشرونوس_تشرونوس_بيبيلين": "chronos.chronos.ChronosPipeline",
    "تشرونوس_تشرونوس_تشرونوس_بيبيلين_بريديكت": "chronos.chronos.ChronosPipeline.predict",
    "تشرونوس_تشرونوس_تشرونوس_بيبيلين_بريديكت_كوانتيليس": "chronos.chronos.ChronosPipeline.predict_quantiles",
    "تشرونوس_تشرونوس_تشرونوس_بيبيلين_فروم_بريترينيد": "chronos.chronos.ChronosPipeline.from_pretrained",
    "تشرونوس_تشرونوس_تشرونوس_بيبيلين_يمبيد": "chronos.chronos.ChronosPipeline.embed",
    "تشرونوس_تشرونوس_تشرونوس_توكينيزير": "chronos.chronos.ChronosTokenizer",
    "تشرونوس_تشرونوس_تشرونوس_توكينيزير_اوتبوت_ترانسفورم": "chronos.chronos.ChronosTokenizer.output_transform",
    "تشرونوس_تشرونوس_تشرونوس_توكينيزير_كونتيكست_ينبوت_ترانسفورم": "chronos.chronos.ChronosTokenizer.context_input_transform",
    "تشرونوس_تشرونوس_تشرونوس_توكينيزير_لابيل_ينبوت_ترانسفورم": "chronos.chronos.ChronosTokenizer.label_input_transform",
    "تشرونوس_تشرونوس_تشرونوس_موديل": "chronos.chronos.ChronosModel",
    "تشرونوس_تشرونوس_تشرونوس_موديل_فوروارد": "chronos.chronos.ChronosModel.forward",
    "تشرونوس_تشرونوس_تشرونوس_موديل_ينكود": "chronos.chronos.ChronosModel.encode",
    "تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس": "chronos.chronos.MeanScaleUniformBins",
    "تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_اوتبوت_ترانسفورم": "chronos.chronos.MeanScaleUniformBins.output_transform",
    "تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_كونتيكست_ينبوت_ترانسفورم": "chronos.chronos.MeanScaleUniformBins.context_input_transform",
    "تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_لابيل_ينبوت_ترانسفورم": "chronos.chronos.MeanScaleUniformBins.label_input_transform",
    "تشرونوس_دف_وتيلس_فاليدات_اند_نورماليز_دف": "chronos.df_utils.validate_and_normalize_df",
    "تشرونوس_دف_وتيلس_فاليدات_دف": "chronos.df_utils.validate_df",
    "تشرونوس_دف_وتيلس_فاليدات_دف_ينبوتس": "chronos.df_utils.validate_df_inputs",
    "تشرونوس_دف_وتيلس_كونفيرت_دف_ينبوت_إلى_قائمة_من_ديكتس_ينبوت": "chronos.df_utils.convert_df_input_to_list_of_dicts_input",
    "تشرونوس_دف_وتيلس_ماك_فوتور_دف": "chronos.df_utils.make_future_df",
    "تشرونوس_دف_وتيلس_نورماليز_دف": "chronos.df_utils.normalize_df",
    "تشرونوس_دف_وتيلس_ينفير_فريق_فروم_دف": "chronos.df_utils.infer_freq_from_df",
    "تشرونوس_وتيلس_ويغتيد_كوانتيل": "chronos.utils.weighted_quantile",
    "تشرونوس_وتيلس_يسار_حشو_اند_ستاك_1D": "chronos.utils.left_pad_and_stack_1D",
    "تشرونوس_وتيلس_ينتيربولات_كوانتيليس": "chronos.utils.interpolate_quantiles",
}

CHRONOS_FORECASTING_CONSTS = {
    "تشرونوس_أساس_TYPE_تشيكينج": "chronos.base.TYPE_CHECKING",
    "تشرونوس_بوتو_وتيلس_CHUNK_SIZE": "chronos.boto_utils.CHUNK_SIZE",
    "تشرونوس_بوتو_وتيلس_TYPE_تشيكينج": "chronos.boto_utils.TYPE_CHECKING",
    "تشرونوس_تشرونوس_2_بيبيلين_TYPE_تشيكينج": "chronos.chronos2.pipeline.TYPE_CHECKING",
    "تشرونوس_تشرونوس_2_ترينير_TYPE_تشيكينج": "chronos.chronos2.trainer.TYPE_CHECKING",
    "تشرونوس_تشرونوس_2_داتاسيت_MAX_ريجيكتيد_سامبليس": "chronos.chronos2.dataset.MAX_REJECTED_SAMPLES",
    "تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_TEST": "chronos.chronos2.dataset.DatasetMode.TEST",
    "تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_TRAIN": "chronos.chronos2.dataset.DatasetMode.TRAIN",
    "تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_فاليداتيون": "chronos.chronos2.dataset.DatasetMode.VALIDATION",
}

IMPORT_MODULES = ['chronos', 'chronos.base', 'chronos.boto_utils', 'chronos.chronos', 'chronos.chronos2.config', 'chronos.chronos2.dataset', 'chronos.chronos2.layers', 'chronos.chronos2.model', 'chronos.chronos2.pipeline', 'chronos.chronos2.preprocess', 'chronos.chronos2.trainer', 'chronos.chronos_bolt', 'chronos.df_utils', 'chronos.utils']
IMPORT_CHECK = r"(?<![\w.])(?:chronos)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CHRONOS_FORECASTING_HELP = [
    "# chronos_forecasting - مكتبة chronos للغة APL",
]

_CHRONOS_FORECASTING_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _chronos_forecasting_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CHRONOS_FORECASTING_CONSTS:
        return CHRONOS_FORECASTING_CONSTS[word]
    if word in CHRONOS_FORECASTING_FUNCS:
        return CHRONOS_FORECASTING_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CHRONOS_FORECASTING_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CHRONOS_FORECASTING_TOKEN.sub(_chronos_forecasting_replace, text)
