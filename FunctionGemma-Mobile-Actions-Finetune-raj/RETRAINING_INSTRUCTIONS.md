# Retraining Instructions for Expanded Mobile Actions

## Overview

You now have **all the necessary files** to retrain your FunctionGemma model with 42 comprehensive mobile action functions.

## Files Provided

1. **`MobileActionsTools_expanded.kt`** - Updated Kotlin tool definitions with 42 functions
2. **`expanded-mobile-actions-training-data.jsonl`** - Training dataset (currently 160 examples, expandable)
3. **`generate_training_data.py`** - Python script to generate more training examples
4. **`TRAINING_DATA_README.md`** - Documentation about the training data

## Quick Start: Retrain Your Model

### Step 1: Expand Training Data (Optional but Recommended)

The current dataset has 160 examples. To expand it to 3000+ examples for better model performance:

```bash
# Edit generate_training_data.py to add more examples for each function
# Then run:
python3 generate_training_data.py
```

**OR** use the existing 160 examples if you want to test quickly first.

### Step 2: Retrain the Model

Use your existing training pipeline. Based on your previous setup, it should look like:

```bash
# Navigate to your training directory
cd /path/to/FunctionGemma-Mobile-Actions-Finetune-raj

# Run your training script (adjust parameters as needed)
python train_model.py \
  --training_data expanded-mobile-actions-training-data.jsonl \
  --model_name google/gemma-2b-it \
  --output_dir ./finetuned_model_expanded \
  --epochs 3 \
  --batch_size 4 \
  --learning_rate 2e-5
```

**Note**: Adjust the command based on your actual training script and setup.

### Step 3: Update Android App

1. **Replace the tools file**:
   ```bash
   # Copy the expanded tools to your Android project
   cp MobileActionsTools_expanded.kt /path/to/your/android/project/app/src/main/java/com/google/ai/edge/gallery/customtasks/mobileactions/MobileActionsTools.kt
   ```

2. **Add Action Classes**: You'll need to create action classes for the new functions in your Android project. For example:

   ```kotlin
   // Add to your Actions.kt file
   data class MakePhoneCallAction(val phoneNumber: String) : Action
   data class SendSMSAction(val phoneNumber: String, val message: String) : Action
   data class ToggleBluetoothAction(val state: String) : Action
   // ... etc for all new functions
   ```

3. **Implement Action Handlers**: In your `MobileActionsAccessibilityService.kt`, add handlers for each new action.

### Step 4: Test the Model

After retraining, test with various queries:

```
✅ "Call mom"
✅ "Send text to John saying I'm running late"
✅ "Turn on Bluetooth"
✅ "Set alarm for 7am"
✅ "Take a photo"
✅ "Open Chrome"
✅ "Set volume to 50"
✅ "Get directions to the airport"
```

## Android Permissions Required

Add these permissions to your `AndroidManifest.xml`:

```xml
<!-- Communication -->
<uses-permission android:name="android.permission.CALL_PHONE" />
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
<uses-permission android:name="android.permission.SEND_SMS" />
<uses-permission android:name="android.permission.READ_SMS" />

<!-- Contacts -->
<uses-permission android:name="android.permission.READ_CONTACTS" />
<uses-permission android:name="android.permission.WRITE_CONTACTS" />

<!-- Calendar -->
<uses-permission android:name="android.permission.READ_CALENDAR" />
<uses-permission android:name="android.permission.WRITE_CALENDAR" />

<!-- Camera -->
<uses-permission android:name="android.permission.CAMERA" />
<uses-permission android:name="android.permission.RECORD_AUDIO" />

<!-- Location -->
<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION" />
<uses-permission android:name="android.permission.ACCESS_COARSE_LOCATION" />

<!-- System Settings -->
<uses-permission android:name="android.permission.WRITE_SETTINGS" />
<uses-permission android:name="android.permission.BLUETOOTH" />
<uses-permission android:name="android.permission.BLUETOOTH_ADMIN" />
<uses-permission android:name="android.permission.CHANGE_WIFI_STATE" />
<uses-permission android:name="android.permission.ACCESS_WIFI_STATE" />
<uses-permission android:name="android.permission.FLASHLIGHT" />

<!-- Notifications -->
<uses-permission android:name="android.permission.BIND_NOTIFICATION_LISTENER_SERVICE" />
```

## Expected Results

After retraining with the expanded dataset:

| Metric | Before | After |
|--------|--------|-------|
| **Functions** | 7 | 42 |
| **Training Examples** | ~100 | 160-3500+ |
| **Categories** | 3 | 9 |
| **Function Recognition** | Good | Excellent |
| **Parameter Extraction** | Fair | Excellent |

## Troubleshooting

### Issue: Model not recognizing new functions

**Solution**: Ensure you're using the retrained model, not the old one. Check your model loading path in the Android app.

### Issue: Training takes too long

**Solution**: 
- Reduce batch size
- Use fewer epochs (2 instead of 3)
- Start with 160 examples, expand later

### Issue: Out of memory during training

**Solution**:
- Reduce batch size to 2 or 1
- Use gradient accumulation
- Train on a machine with more RAM/GPU memory

## Next Steps

1. ✅ **Retrain the model** with the provided training data
2. ✅ **Update Android app** with new MobileActionsTools.kt
3. ✅ **Add action implementations** for all 42 functions
4. ✅ **Request permissions** at runtime
5. ✅ **Test thoroughly** with diverse queries
6. ✅ **Deploy** to your device

## Support

If you encounter issues:

1. Check that all files are in the correct locations
2. Verify your training environment is set up correctly
3. Ensure Android permissions are properly requested
4. Test with simple queries first before complex ones

## Summary

You now have:
- ✅ 42 comprehensive mobile action functions
- ✅ Training data in JSONL format
- ✅ Updated Kotlin tool definitions
- ✅ Documentation and instructions

**You're ready to retrain your model!** 🚀
