package com.google.ai.edge.gallery.customtasks.mobileactions

import android.util.Log
import com.google.ai.edge.litertlm.Tool
import com.google.ai.edge.litertlm.ToolParam

private const val TAG = "ExpandedMobileActionsTools"

class MobileActionsTools(val onFunctionCalled: (Action) -> Unit) {
  
  // ==================== EXISTING FUNCTIONS ====================
  
  /** Turns on flashlight. */
  @Tool(description = "Turns the flashlight on")
  fun turnOnFlashlight(): Map<String, String> {
    Log.d(TAG, "turn on flashlight")
    onFunctionCalled(FlashlightAction(enable = true))
    return mapOf("result" to "success")
  }

  /** Turns off flashlight. */
  @Tool(description = "Turns the flashlight off")
  fun turnOffFlashlight(): Map<String, String> {
    Log.d(TAG, "turn off flashlight")
    onFunctionCalled(FlashlightAction(enable = false))
    return mapOf("result" to "success")
  }

  /** Creates contact. */
  @Tool(description = "Creates a contact in the phone's contact list.")
  fun createContact(
    @ToolParam(description = "The first name of the contact.") firstName: String,
    @ToolParam(description = "The last name of the contact.") lastName: String,
    @ToolParam(description = "The phone number of the contact.") phoneNumber: String,
    @ToolParam(description = "The email address of the contact.") email: String,
  ): Map<String, String> {
    Log.d(TAG, "create contact: $firstName $lastName")
    onFunctionCalled(CreateContactAction(firstName, lastName, phoneNumber, email))
    return mapOf("result" to "success", "contact" to "$firstName $lastName")
  }

  /** Sends email. */
  @Tool(description = "Sends an email.")
  fun sendEmail(
    @ToolParam(description = "The email address of the recipient.") to: String,
    @ToolParam(description = "The subject of the email.") subject: String,
    @ToolParam(description = "The body of the email.") body: String,
  ): Map<String, String> {
    Log.d(TAG, "send email to: $to")
    onFunctionCalled(SendEmailAction(to, subject, body))
    return mapOf("result" to "success")
  }

  /** Shows location on map. */
  @Tool(description = "Shows a location on the map.")
  fun showLocationOnMap(
    @ToolParam(description = "The location to search for. May be the name of a place, a business, or an address.")
    location: String
  ): Map<String, String> {
    Log.d(TAG, "show location: $location")
    onFunctionCalled(ShowLocationOnMap(location))
    return mapOf("result" to "success")
  }

  /** Opens wifi settings. */
  @Tool(description = "Opens the WiFi settings.")
  fun openWifiSettings(): Map<String, String> {
    Log.d(TAG, "open wifi settings")
    onFunctionCalled(OpenWifiSettingsAction())
    return mapOf("result" to "success")
  }

  /** Creates calendar events. */
  @Tool(description = "Creates a new calendar event.")
  fun createCalendarEvent(
    @ToolParam(description = "The date and time of the event in the format YYYY-MM-DDTHH:MM:SS.")
    datetime: String,
    @ToolParam(description = "The title of the event.") title: String,
  ): Map<String, String> {
    Log.d(TAG, "create calendar event: $title at $datetime")
    onFunctionCalled(CreateCalendarEventAction(datetime, title))
    return mapOf("result" to "success")
  }

  // ==================== COMMUNICATION FUNCTIONS ====================
  
  /** Makes a phone call. */
  @Tool(description = "Makes a phone call to a contact or phone number.")
  fun makePhoneCall(
    @ToolParam(description = "The phone number or contact name to call.") phoneNumber: String
  ): Map<String, String> {
    Log.d(TAG, "make phone call to: $phoneNumber")
    onFunctionCalled(MakePhoneCallAction(phoneNumber))
    return mapOf("result" to "success", "calling" to phoneNumber)
  }

  /** Sends an SMS message. */
  @Tool(description = "Sends an SMS text message.")
  fun sendSMS(
    @ToolParam(description = "The phone number or contact name to send the message to.") phoneNumber: String,
    @ToolParam(description = "The message content to send.") message: String
  ): Map<String, String> {
    Log.d(TAG, "send SMS to: $phoneNumber")
    onFunctionCalled(SendSMSAction(phoneNumber, message))
    return mapOf("result" to "success")
  }

  /** Reads recent SMS messages. */
  @Tool(description = "Reads recent SMS messages from a contact or all messages.")
  fun readSMS(
    @ToolParam(description = "Optional contact name or phone number to filter messages. Leave empty for all messages.")
    contactFilter: String = ""
  ): Map<String, String> {
    Log.d(TAG, "read SMS, filter: $contactFilter")
    onFunctionCalled(ReadSMSAction(contactFilter))
    return mapOf("result" to "success")
  }

  /** Answers an incoming call. */
  @Tool(description = "Answers an incoming phone call.")
  fun answerCall(): Map<String, String> {
    Log.d(TAG, "answer call")
    onFunctionCalled(AnswerCallAction())
    return mapOf("result" to "success")
  }

  /** Rejects an incoming call. */
  @Tool(description = "Rejects or declines an incoming phone call.")
  fun rejectCall(): Map<String, String> {
    Log.d(TAG, "reject call")
    onFunctionCalled(RejectCallAction())
    return mapOf("result" to "success")
  }

  /** Gets call log history. */
  @Tool(description = "Retrieves recent call history log.")
  fun getCallLog(
    @ToolParam(description = "Number of recent calls to retrieve. Default is 10.") count: Int = 10
  ): Map<String, String> {
    Log.d(TAG, "get call log, count: $count")
    onFunctionCalled(GetCallLogAction(count))
    return mapOf("result" to "success")
  }

  // ==================== CALENDAR & REMINDERS ====================
  
  /** Updates a calendar event. */
  @Tool(description = "Updates an existing calendar event.")
  fun updateCalendarEvent(
    @ToolParam(description = "The title of the event to update.") eventTitle: String,
    @ToolParam(description = "The new date and time in format YYYY-MM-DDTHH:MM:SS.")
    newDatetime: String
  ): Map<String, String> {
    Log.d(TAG, "update calendar event: $eventTitle")
    onFunctionCalled(UpdateCalendarEventAction(eventTitle, newDatetime))
    return mapOf("result" to "success")
  }

  /** Deletes a calendar event. */
  @Tool(description = "Deletes a calendar event.")
  fun deleteCalendarEvent(
    @ToolParam(description = "The title of the event to delete.") eventTitle: String
  ): Map<String, String> {
    Log.d(TAG, "delete calendar event: $eventTitle")
    onFunctionCalled(DeleteCalendarEventAction(eventTitle))
    return mapOf("result" to "success")
  }

  /** Sets an alarm. */
  @Tool(description = "Sets an alarm or timer.")
  fun setAlarm(
    @ToolParam(description = "The time for the alarm in format HH:MM (24-hour format).")
    time: String,
    @ToolParam(description = "Optional label or description for the alarm.") label: String = ""
  ): Map<String, String> {
    Log.d(TAG, "set alarm: $time, label: $label")
    onFunctionCalled(SetAlarmAction(time, label))
    return mapOf("result" to "success")
  }

  /** Sets a reminder. */
  @Tool(description = "Creates a reminder notification.")
  fun setReminder(
    @ToolParam(description = "The reminder message or title.") message: String,
    @ToolParam(description = "The date and time for the reminder in format YYYY-MM-DDTHH:MM:SS.")
    datetime: String
  ): Map<String, String> {
    Log.d(TAG, "set reminder: $message at $datetime")
    onFunctionCalled(SetReminderAction(message, datetime))
    return mapOf("result" to "success")
  }

  // ==================== CONTACTS ====================
  
  /** Searches for a contact. */
  @Tool(description = "Searches for a contact by name.")
  fun searchContact(
    @ToolParam(description = "The name of the contact to search for.") name: String
  ): Map<String, String> {
    Log.d(TAG, "search contact: $name")
    onFunctionCalled(SearchContactAction(name))
    return mapOf("result" to "success", "searching" to name)
  }

  /** Deletes a contact. */
  @Tool(description = "Deletes a contact from the phone's contact list.")
  fun deleteContact(
    @ToolParam(description = "The name of the contact to delete.") name: String
  ): Map<String, String> {
    Log.d(TAG, "delete contact: $name")
    onFunctionCalled(DeleteContactAction(name))
    return mapOf("result" to "success")
  }

  // ==================== MEDIA CONTROL ====================
  
  /** Plays music. */
  @Tool(description = "Plays music or resumes media playback.")
  fun playMusic(
    @ToolParam(description = "Optional song name, artist, or playlist to play.") query: String = ""
  ): Map<String, String> {
    Log.d(TAG, "play music: $query")
    onFunctionCalled(PlayMusicAction(query))
    return mapOf("result" to "success")
  }

  /** Pauses music. */
  @Tool(description = "Pauses music or media playback.")
  fun pauseMusic(): Map<String, String> {
    Log.d(TAG, "pause music")
    onFunctionCalled(PauseMusicAction())
    return mapOf("result" to "success")
  }

  /** Skips to next track. */
  @Tool(description = "Skips to the next track or song.")
  fun nextTrack(): Map<String, String> {
    Log.d(TAG, "next track")
    onFunctionCalled(NextTrackAction())
    return mapOf("result" to "success")
  }

  /** Goes to previous track. */
  @Tool(description = "Goes back to the previous track or song.")
  fun previousTrack(): Map<String, String> {
    Log.d(TAG, "previous track")
    onFunctionCalled(PreviousTrackAction())
    return mapOf("result" to "success")
  }

  /** Sets volume level. */
  @Tool(description = "Sets the device volume level.")
  fun setVolume(
    @ToolParam(description = "Volume level from 0 to 100, or keywords like 'max', 'mute', 'half'.")
    level: String
  ): Map<String, String> {
    Log.d(TAG, "set volume: $level")
    onFunctionCalled(SetVolumeAction(level))
    return mapOf("result" to "success")
  }

  // ==================== CAMERA & PHOTOS ====================
  
  /** Takes a photo. */
  @Tool(description = "Takes a photo using the camera.")
  fun takePhoto(): Map<String, String> {
    Log.d(TAG, "take photo")
    onFunctionCalled(TakePhotoAction())
    return mapOf("result" to "success")
  }

  /** Records a video. */
  @Tool(description = "Starts recording a video.")
  fun recordVideo(): Map<String, String> {
    Log.d(TAG, "record video")
    onFunctionCalled(RecordVideoAction())
    return mapOf("result" to "success")
  }

  /** Opens gallery. */
  @Tool(description = "Opens the photo gallery or photos app.")
  fun openGallery(): Map<String, String> {
    Log.d(TAG, "open gallery")
    onFunctionCalled(OpenGalleryAction())
    return mapOf("result" to "success")
  }

  // ==================== SYSTEM SETTINGS ====================
  
  /** Toggles WiFi. */
  @Tool(description = "Turns WiFi on or off.")
  fun toggleWifi(
    @ToolParam(description = "Set to 'on' to enable WiFi, 'off' to disable it.") state: String
  ): Map<String, String> {
    Log.d(TAG, "toggle wifi: $state")
    onFunctionCalled(ToggleWifiAction(state))
    return mapOf("result" to "success")
  }

  /** Toggles Bluetooth. */
  @Tool(description = "Turns Bluetooth on or off.")
  fun toggleBluetooth(
    @ToolParam(description = "Set to 'on' to enable Bluetooth, 'off' to disable it.") state: String
  ): Map<String, String> {
    Log.d(TAG, "toggle bluetooth: $state")
    onFunctionCalled(ToggleBluetoothAction(state))
    return mapOf("result" to "success")
  }

  /** Toggles airplane mode. */
  @Tool(description = "Turns airplane mode on or off.")
  fun toggleAirplaneMode(
    @ToolParam(description = "Set to 'on' to enable airplane mode, 'off' to disable it.")
    state: String
  ): Map<String, String> {
    Log.d(TAG, "toggle airplane mode: $state")
    onFunctionCalled(ToggleAirplaneModeAction(state))
    return mapOf("result" to "success")
  }

  /** Sets screen brightness. */
  @Tool(description = "Adjusts the screen brightness level.")
  fun setBrightness(
    @ToolParam(description = "Brightness level from 0 to 100, or keywords like 'max', 'min', 'auto'.")
    level: String
  ): Map<String, String> {
    Log.d(TAG, "set brightness: $level")
    onFunctionCalled(SetBrightnessAction(level))
    return mapOf("result" to "success")
  }

  /** Toggles Do Not Disturb mode. */
  @Tool(description = "Turns Do Not Disturb mode on or off.")
  fun toggleDoNotDisturb(
    @ToolParam(description = "Set to 'on' to enable DND, 'off' to disable it.") state: String
  ): Map<String, String> {
    Log.d(TAG, "toggle DND: $state")
    onFunctionCalled(ToggleDoNotDisturbAction(state))
    return mapOf("result" to "success")
  }

  /** Sets ringer mode. */
  @Tool(description = "Sets the phone ringer mode.")
  fun setRingerMode(
    @ToolParam(description = "Mode: 'silent', 'vibrate', or 'normal'.") mode: String
  ): Map<String, String> {
    Log.d(TAG, "set ringer mode: $mode")
    onFunctionCalled(SetRingerModeAction(mode))
    return mapOf("result" to "success")
  }

  // ==================== NAVIGATION & LOCATION ====================
  
  /** Gets directions to a location. */
  @Tool(description = "Gets navigation directions to a destination.")
  fun getDirections(
    @ToolParam(description = "The destination address or place name.") destination: String,
    @ToolParam(description = "Optional travel mode: 'driving', 'walking', 'transit', 'bicycling'.")
    mode: String = "driving"
  ): Map<String, String> {
    Log.d(TAG, "get directions to: $destination, mode: $mode")
    onFunctionCalled(GetDirectionsAction(destination, mode))
    return mapOf("result" to "success")
  }

  /** Shares current location. */
  @Tool(description = "Shares the current location.")
  fun shareLocation(): Map<String, String> {
    Log.d(TAG, "share location")
    onFunctionCalled(ShareLocationAction())
    return mapOf("result" to "success")
  }

  // ==================== APP MANAGEMENT ====================
  
  /** Opens an application. */
  @Tool(description = "Opens or launches an application.")
  fun openApp(
    @ToolParam(description = "The name of the app to open (e.g., 'Chrome', 'Gmail', 'YouTube').")
    appName: String
  ): Map<String, String> {
    Log.d(TAG, "open app: $appName")
    onFunctionCalled(OpenAppAction(appName))
    return mapOf("result" to "success", "app" to appName)
  }

  /** Closes an application. */
  @Tool(description = "Closes or force stops an application.")
  fun closeApp(
    @ToolParam(description = "The name of the app to close.") appName: String
  ): Map<String, String> {
    Log.d(TAG, "close app: $appName")
    onFunctionCalled(CloseAppAction(appName))
    return mapOf("result" to "success")
  }

  /** Searches the web. */
  @Tool(description = "Performs a web search.")
  fun searchWeb(
    @ToolParam(description = "The search query.") query: String
  ): Map<String, String> {
    Log.d(TAG, "search web: $query")
    onFunctionCalled(SearchWebAction(query))
    return mapOf("result" to "success")
  }

  /** Opens a URL. */
  @Tool(description = "Opens a URL in the default browser.")
  fun openUrl(
    @ToolParam(description = "The URL to open.") url: String
  ): Map<String, String> {
    Log.d(TAG, "open URL: $url")
    onFunctionCalled(OpenUrlAction(url))
    return mapOf("result" to "success")
  }

  // ==================== NOTIFICATIONS ====================
  
  /** Reads recent notifications. */
  @Tool(description = "Reads recent notifications.")
  fun readNotifications(
    @ToolParam(description = "Number of recent notifications to read. Default is 5.")
    count: Int = 5
  ): Map<String, String> {
    Log.d(TAG, "read notifications, count: $count")
    onFunctionCalled(ReadNotificationsAction(count))
    return mapOf("result" to "success")
  }

  /** Clears all notifications. */
  @Tool(description = "Clears all notifications or notifications from a specific app.")
  fun clearNotifications(
    @ToolParam(description = "Optional app name to clear notifications from. Leave empty to clear all.")
    appName: String = ""
  ): Map<String, String> {
    Log.d(TAG, "clear notifications, app: $appName")
    onFunctionCalled(ClearNotificationsAction(appName))
    return mapOf("result" to "success")
  }

  /** Replies to a notification. */
  @Tool(description = "Sends a quick reply to a notification.")
  fun replyToNotification(
    @ToolParam(description = "The app or contact to reply to.") target: String,
    @ToolParam(description = "The reply message.") message: String
  ): Map<String, String> {
    Log.d(TAG, "reply to notification: $target")
    onFunctionCalled(ReplyToNotificationAction(target, message))
    return mapOf("result" to "success")
  }
}
