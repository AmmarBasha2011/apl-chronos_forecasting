# مكتبة chronos_forecasting للغة APL

مكتبة chronos للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `chronos`.

## التثبيت

```
عمار مكتبة تحميل chronos_forecasting
```

أو من داخل مشروعك:

```apl
استورد chronos
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `chronos`، فلازم تكون متسطبة:

```
pip install chronos-forecasting
```

## الكلمات اللي بتضيفها

**130 عنصراً عربياً** (الدوال: 121، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين` | `chronos.base.BaseChronosPipeline` | دالة |
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت` | `chronos.base.BaseChronosPipeline.predict` | دالة |
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_دف` | `chronos.base.BaseChronosPipeline.predict_df` | دالة |
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_فيف` | `chronos.base.BaseChronosPipeline.predict_fev` | دالة |
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين_بريديكت_كوانتيليس` | `chronos.base.BaseChronosPipeline.predict_quantiles` | دالة |
| `تشرونوس_أساس_أساس_تشرونوس_بيبيلين_فروم_بريترينيد` | `chronos.base.BaseChronosPipeline.from_pretrained` | دالة |
| `تشرونوس_أساس_بيبيلين_ريجيستري` | `chronos.base.PipelineRegistry` | دالة |
| `تشرونوس_أساس_فوريكاست_نوع` | `chronos.base.ForecastType` | دالة |
| `تشرونوس_بوتو_وتيلس_دونلود_موديل_فيليس_فروم_س_3` | `chronos.boto_utils.download_model_files_from_s3` | دالة |
| `تشرونوس_بوتو_وتيلس_دونلود_موديل_فيليس_فروم_كلاودفرونت` | `chronos.boto_utils.download_model_files_from_cloudfront` | دالة |
| `تشرونوس_بوتو_وتيلس_ذاكرة_مؤقتة_موديل_فروم_س_3` | `chronos.boto_utils.cache_model_from_s3` | دالة |
| `تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_فوريكاستينج_إعداد` | `chronos.chronos2.config.Chronos2ForecastingConfig` | دالة |
| `تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_فوريكاستينج_إعداد_يديتابل_فيلدس` | `chronos.chronos2.config.Chronos2ForecastingConfig.editable_fields` | دالة |
| `تشرونوس_تشرونوس_2_إعداد_تشرونوس_2_كور_إعداد` | `chronos.chronos2.config.Chronos2CoreConfig` | دالة |
| `تشرونوس_تشرونوس_2_بريبروسيس_بريباريد_ينبوت` | `chronos.chronos2.preprocess.PreparedInput` | دالة |
| `تشرونوس_تشرونوس_2_بريبروسيس_فروم_بيانات_فرام` | `chronos.chronos2.preprocess.from_data_frame` | دالة |
| `تشرونوس_تشرونوس_2_بريبروسيس_فروم_تينسور` | `chronos.chronos2.preprocess.from_tensor` | دالة |
| `تشرونوس_تشرونوس_2_بريبروسيس_فروم_قائمة_من_تينسورس` | `chronos.chronos2.preprocess.from_list_of_tensors` | دالة |
| `تشرونوس_تشرونوس_2_بريبروسيس_فروم_قائمة_من_ديكتس` | `chronos.chronos2.preprocess.from_list_of_dicts` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين` | `chronos.chronos2.pipeline.Chronos2Pipeline` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت` | `chronos.chronos2.pipeline.Chronos2Pipeline.predict` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_دف` | `chronos.chronos2.pipeline.Chronos2Pipeline.predict_df` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_فيف` | `chronos.chronos2.pipeline.Chronos2Pipeline.predict_fev` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_بريديكت_كوانتيليس` | `chronos.chronos2.pipeline.Chronos2Pipeline.predict_quantiles` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_ساف_بريترينيد` | `chronos.chronos2.pipeline.Chronos2Pipeline.save_pretrained` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_فروم_بريترينيد` | `chronos.chronos2.pipeline.Chronos2Pipeline.from_pretrained` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_فيت` | `chronos.chronos2.pipeline.Chronos2Pipeline.fit` | دالة |
| `تشرونوس_تشرونوس_2_بيبيلين_تشرونوس_2_بيبيلين_يمبيد` | `chronos.chronos2.pipeline.Chronos2Pipeline.embed` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير` | `chronos.chronos2.trainer.Chronos2Trainer` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير_جلب_ترين_داتالودير` | `chronos.chronos2.trainer.Chronos2Trainer.get_train_dataloader` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_تشرونوس_2_ترينير_جلب_يفال_داتالودير` | `chronos.chronos2.trainer.Chronos2Trainer.get_eval_dataloader` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_سيد_وركير` | `chronos.chronos2.trainer.seed_worker` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_يفالوات_اند_ساف_فينال_ستيب_رد_نداء` | `chronos.chronos2.trainer.EvaluateAndSaveFinalStepCallback` | دالة |
| `تشرونوس_تشرونوس_2_ترينير_يفالوات_اند_ساف_فينال_ستيب_رد_نداء_عند_ستيب_نهاية` | `chronos.chronos2.trainer.EvaluateAndSaveFinalStepCallback.on_step_end` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_تشرونوس_2_داتاسيت` | `chronos.chronos2.dataset.Chronos2Dataset` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_تشرونوس_2_داتاسيت_كونفيرت_ينبوتس` | `chronos.chronos2.dataset.Chronos2Dataset.convert_inputs` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط` | `chronos.chronos2.dataset.DatasetMode` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_فاليدات_اند_بريبار_سينجل_قاموس_تاسك` | `chronos.chronos2.dataset.validate_and_prepare_single_dict_task` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_فاليدات_بريباريد_ستشيما` | `chronos.chronos2.dataset.validate_prepared_schema` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_تينسور_ينبوت_إلى_قائمة_من_ديكتس_ينبوت` | `chronos.chronos2.dataset.convert_tensor_input_to_list_of_dicts_input` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_فيف_نافذة_إلى_قائمة_من_ديكتس_ينبوت` | `chronos.chronos2.dataset.convert_fev_window_to_list_of_dicts_input` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_كونفيرت_قائمة_من_تينسورس_ينبوت_إلى_قائمة_من_ديكتس_ينبوت` | `chronos.chronos2.dataset.convert_list_of_tensors_input_to_list_of_dicts_input` | دالة |
| `تشرونوس_تشرونوس_2_داتاسيت_يسار_حشو_اند_كات_2D` | `chronos.chronos2.dataset.left_pad_and_cat_2D` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_MHA` | `chronos.chronos2.layers.MHA` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_MHA_فوروارد` | `chronos.chronos2.layers.MHA.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_MLP` | `chronos.chronos2.layers.MLP` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_MLP_فوروارد` | `chronos.chronos2.layers.MLP.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_اتينتيون_اوتبوت` | `chronos.chronos2.layers.AttentionOutput` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج` | `chronos.chronos2.layers.Chronos2RotaryEmbedding` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_ابلي_روتاري_بوس_يمب` | `chronos.chronos2.layers.Chronos2RotaryEmbedding.apply_rotary_pos_emb` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_دوّر_هالف` | `chronos.chronos2.layers.Chronos2RotaryEmbedding.rotate_half` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_فوروارد` | `chronos.chronos2.layers.Chronos2RotaryEmbedding.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_روتاري_يمبيدينج_كومبوت_افتراضي_روب_باراميتيرس` | `chronos.chronos2.layers.Chronos2RotaryEmbedding.compute_default_rope_parameters` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_لير_نورم` | `chronos.chronos2.layers.Chronos2LayerNorm` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_تشرونوس_2_لير_نورم_فوروارد` | `chronos.chronos2.layers.Chronos2LayerNorm.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_جمّع_سيلف_اتينتيون` | `chronos.chronos2.layers.GroupSelfAttention` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_جمّع_سيلف_اتينتيون_فوروارد` | `chronos.chronos2.layers.GroupSelfAttention.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_ريسيدوال_بلوك` | `chronos.chronos2.layers.ResidualBlock` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_ريسيدوال_بلوك_فوروارد` | `chronos.chronos2.layers.ResidualBlock.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_فيد_فوروارد` | `chronos.chronos2.layers.FeedForward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_فيد_فوروارد_فوروارد` | `chronos.chronos2.layers.FeedForward.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_وقت_سيلف_اتينتيون` | `chronos.chronos2.layers.TimeSelfAttention` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_وقت_سيلف_اتينتيون_فوروارد` | `chronos.chronos2.layers.TimeSelfAttention.forward` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_وقت_كروس_اتينتيون` | `chronos.chronos2.layers.TimeCrossAttention` | دالة |
| `تشرونوس_تشرونوس_2_ليرس_وقت_كروس_اتينتيون_فوروارد` | `chronos.chronos2.layers.TimeCrossAttention.forward` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_اوتبوت` | `chronos.chronos2.model.Chronos2Output` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل` | `chronos.chronos2.model.Chronos2Model` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل_فوروارد` | `chronos.chronos2.model.Chronos2Model.forward` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_موديل_ينكود` | `chronos.chronos2.model.Chronos2Model.encode` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير` | `chronos.chronos2.model.Chronos2Encoder` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_اوتبوت` | `chronos.chronos2.model.Chronos2EncoderOutput` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك` | `chronos.chronos2.model.Chronos2EncoderBlock` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك_اوتبوت` | `chronos.chronos2.model.Chronos2EncoderBlockOutput` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_بلوك_فوروارد` | `chronos.chronos2.model.Chronos2EncoderBlock.forward` | دالة |
| `تشرونوس_تشرونوس_2_موديل_تشرونوس_2_ينكودير_فوروارد` | `chronos.chronos2.model.Chronos2Encoder.forward` | دالة |
| `تشرونوس_تشرونوس_بولت_باتش` | `chronos.chronos_bolt.Patch` | دالة |
| `تشرونوس_تشرونوس_بولت_باتش_فوروارد` | `chronos.chronos_bolt.Patch.forward` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_إعداد` | `chronos.chronos_bolt.ChronosBoltConfig` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_اوتبوت` | `chronos.chronos_bolt.ChronosBoltOutput` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين` | `chronos.chronos_bolt.ChronosBoltPipeline` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_بريديكت` | `chronos.chronos_bolt.ChronosBoltPipeline.predict` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_بريديكت_كوانتيليس` | `chronos.chronos_bolt.ChronosBoltPipeline.predict_quantiles` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_فروم_بريترينيد` | `chronos.chronos_bolt.ChronosBoltPipeline.from_pretrained` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_بيبيلين_يمبيد` | `chronos.chronos_bolt.ChronosBoltPipeline.embed` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج` | `chronos.chronos_bolt.ChronosBoltModelForForecasting` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_ديكود` | `chronos.chronos_bolt.ChronosBoltModelForForecasting.decode` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_فوروارد` | `chronos.chronos_bolt.ChronosBoltModelForForecasting.forward` | دالة |
| `تشرونوس_تشرونوس_بولت_تشرونوس_بولت_موديل_فور_فوريكاستينج_ينكود` | `chronos.chronos_bolt.ChronosBoltModelForForecasting.encode` | دالة |
| `تشرونوس_تشرونوس_بولت_ريسيدوال_بلوك` | `chronos.chronos_bolt.ResidualBlock` | دالة |
| `تشرونوس_تشرونوس_بولت_ريسيدوال_بلوك_فوروارد` | `chronos.chronos_bolt.ResidualBlock.forward` | دالة |
| `تشرونوس_تشرونوس_بولت_ينستانك_نورم` | `chronos.chronos_bolt.InstanceNorm` | دالة |
| `تشرونوس_تشرونوس_بولت_ينستانك_نورم_فوروارد` | `chronos.chronos_bolt.InstanceNorm.forward` | دالة |
| `تشرونوس_تشرونوس_بولت_ينستانك_نورم_ينفيرس` | `chronos.chronos_bolt.InstanceNorm.inverse` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_إعداد` | `chronos.chronos.ChronosConfig` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_إعداد_إنشاء_توكينيزير` | `chronos.chronos.ChronosConfig.create_tokenizer` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_بيبيلين` | `chronos.chronos.ChronosPipeline` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_بيبيلين_بريديكت` | `chronos.chronos.ChronosPipeline.predict` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_بيبيلين_بريديكت_كوانتيليس` | `chronos.chronos.ChronosPipeline.predict_quantiles` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_بيبيلين_فروم_بريترينيد` | `chronos.chronos.ChronosPipeline.from_pretrained` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_بيبيلين_يمبيد` | `chronos.chronos.ChronosPipeline.embed` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_توكينيزير` | `chronos.chronos.ChronosTokenizer` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_توكينيزير_اوتبوت_ترانسفورم` | `chronos.chronos.ChronosTokenizer.output_transform` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_توكينيزير_كونتيكست_ينبوت_ترانسفورم` | `chronos.chronos.ChronosTokenizer.context_input_transform` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_توكينيزير_لابيل_ينبوت_ترانسفورم` | `chronos.chronos.ChronosTokenizer.label_input_transform` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_موديل` | `chronos.chronos.ChronosModel` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_موديل_فوروارد` | `chronos.chronos.ChronosModel.forward` | دالة |
| `تشرونوس_تشرونوس_تشرونوس_موديل_ينكود` | `chronos.chronos.ChronosModel.encode` | دالة |
| `تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس` | `chronos.chronos.MeanScaleUniformBins` | دالة |
| `تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_اوتبوت_ترانسفورم` | `chronos.chronos.MeanScaleUniformBins.output_transform` | دالة |
| `تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_كونتيكست_ينبوت_ترانسفورم` | `chronos.chronos.MeanScaleUniformBins.context_input_transform` | دالة |
| `تشرونوس_تشرونوس_متوسط_سكال_ونيفورم_بينس_لابيل_ينبوت_ترانسفورم` | `chronos.chronos.MeanScaleUniformBins.label_input_transform` | دالة |
| `تشرونوس_دف_وتيلس_فاليدات_اند_نورماليز_دف` | `chronos.df_utils.validate_and_normalize_df` | دالة |
| `تشرونوس_دف_وتيلس_فاليدات_دف` | `chronos.df_utils.validate_df` | دالة |
| `تشرونوس_دف_وتيلس_فاليدات_دف_ينبوتس` | `chronos.df_utils.validate_df_inputs` | دالة |
| `تشرونوس_دف_وتيلس_كونفيرت_دف_ينبوت_إلى_قائمة_من_ديكتس_ينبوت` | `chronos.df_utils.convert_df_input_to_list_of_dicts_input` | دالة |
| `تشرونوس_دف_وتيلس_ماك_فوتور_دف` | `chronos.df_utils.make_future_df` | دالة |
| `تشرونوس_دف_وتيلس_نورماليز_دف` | `chronos.df_utils.normalize_df` | دالة |
| `تشرونوس_دف_وتيلس_ينفير_فريق_فروم_دف` | `chronos.df_utils.infer_freq_from_df` | دالة |
| `تشرونوس_وتيلس_ويغتيد_كوانتيل` | `chronos.utils.weighted_quantile` | دالة |
| `تشرونوس_وتيلس_يسار_حشو_اند_ستاك_1D` | `chronos.utils.left_pad_and_stack_1D` | دالة |
| `تشرونوس_وتيلس_ينتيربولات_كوانتيليس` | `chronos.utils.interpolate_quantiles` | دالة |
| `تشرونوس_أساس_TYPE_تشيكينج` | `chronos.base.TYPE_CHECKING` | ثابت |
| `تشرونوس_بوتو_وتيلس_CHUNK_SIZE` | `chronos.boto_utils.CHUNK_SIZE` | ثابت |
| `تشرونوس_بوتو_وتيلس_TYPE_تشيكينج` | `chronos.boto_utils.TYPE_CHECKING` | ثابت |
| `تشرونوس_تشرونوس_2_بيبيلين_TYPE_تشيكينج` | `chronos.chronos2.pipeline.TYPE_CHECKING` | ثابت |
| `تشرونوس_تشرونوس_2_ترينير_TYPE_تشيكينج` | `chronos.chronos2.trainer.TYPE_CHECKING` | ثابت |
| `تشرونوس_تشرونوس_2_داتاسيت_MAX_ريجيكتيد_سامبليس` | `chronos.chronos2.dataset.MAX_REJECTED_SAMPLES` | ثابت |
| `تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_TEST` | `chronos.chronos2.dataset.DatasetMode.TEST` | ثابت |
| `تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_TRAIN` | `chronos.chronos2.dataset.DatasetMode.TRAIN` | ثابت |
| `تشرونوس_تشرونوس_2_داتاسيت_داتاسيت_نمط_فاليداتيون` | `chronos.chronos2.dataset.DatasetMode.VALIDATION` | ثابت |
