package com.echalan

import android.app.Application
import androidx.room.Room
import com.echalan.database.AppDatabase
import com.echalan.repository.ApiService
import com.echalan.repository.CameraRepository
import retrofit2.Retrofit
import retrofit2.converter.gson.GsonConverterFactory

class EChalanApplication : Application() {
    lateinit var cameraRepository: CameraRepository
    
    override fun onCreate() {
        super.onCreate()
        
        // Initialize Room database
        val database = Room.databaseBuilder(
            applicationContext,
            AppDatabase::class.java,
            "echalan-db"
        ).build()
        
        // Initialize Retrofit
        val retrofit = Retrofit.Builder()
            .baseUrl("http://127.0.0.1:8000/api/v1/")
            .addConverterFactory(GsonConverterFactory.create())
            .build()
        
        val apiService = retrofit.create(ApiService::class.java)
        
        // Initialize repository
        cameraRepository = CameraRepository(apiService, database.cameraDao())
    }
}

