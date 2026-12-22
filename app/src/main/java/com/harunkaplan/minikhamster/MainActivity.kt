package com.harunkaplan.minikhamster

import android.app.Activity
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import android.provider.Settings
import android.widget.Button
import android.widget.LinearLayout
import android.widget.TextView

class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val layout = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setPadding(28, 48, 28, 24)
        }
        layout.addView(TextView(this).apply {
            text = "🐹 Minik Hamster\n\nHamsterı ekranda göstermek için ekran üstü izni gerekiyor."
            textSize = 21f
        })
        val permission = Button(this).apply {
            text = "Ekran üzerinde gösterme izni"
            setOnClickListener {
                if (!Settings.canDrawOverlays(this@MainActivity)) {
                    startActivity(Intent(Settings.ACTION_MANAGE_OVERLAY_PERMISSION,
                        Uri.parse("package:$packageName")))
                } else startHamster()
            }
        }
        layout.addView(permission)
        layout.addView(Button(this).apply {
            text = "Hamsterı başlat"
            setOnClickListener {
                if (Settings.canDrawOverlays(this@MainActivity)) startHamster()
                else permission.performClick()
            }
        })
        layout.addView(Button(this).apply {
            text = "Hamsterı durdur"
            setOnClickListener { stopService(Intent(this@MainActivity, HamsterOverlayService::class.java)) }
        })
        setContentView(layout)
    }

    override fun onResume() {
        super.onResume()
        if (Settings.canDrawOverlays(this)) startHamster()
    }

    private fun startHamster() {
        val intent = Intent(this, HamsterOverlayService::class.java)
        if (android.os.Build.VERSION.SDK_INT >= 26) startForegroundService(intent) else startService(intent)
    }
}
