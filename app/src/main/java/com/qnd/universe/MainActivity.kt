package com.qnd.universe

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Add
import androidx.compose.material.icons.filled.CheckCircle
import androidx.compose.material.icons.filled.Delete
import androidx.compose.material.icons.filled.Public
import androidx.compose.material.icons.filled.TaskAlt
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import org.json.JSONArray
import org.json.JSONObject
import java.util.UUID

private data class QndItem(val id:String,val title:String,val detail:String,val done:Boolean=false)
class MainActivity : ComponentActivity() {
    private val prefs by lazy { getSharedPreferences("qnd_local_v1", MODE_PRIVATE) }
    private fun read(key:String): List<QndItem> {
        val a=try { JSONArray(prefs.getString(key,"[]")) } catch (_:Exception) { JSONArray() }
        return List(a.length()) { i -> val o=a.getJSONObject(i); QndItem(o.optString("id"),o.optString("title"),o.optString("detail"),o.optBoolean("done")) }
    }
    private fun save(key:String,items:List<QndItem>) {
        val a=JSONArray(); items.forEach { a.put(JSONObject().put("id",it.id).put("title",it.title).put("detail",it.detail).put("done",it.done)) }
        prefs.edit().putString(key,a.toString()).apply()
    }
    override fun onCreate(savedInstanceState:Bundle?) { super.onCreate(savedInstanceState)
        setContent { QndApp(read("entities"),read("tasks"),{save("entities",it)},{save("tasks",it)}) }
    }
}
private val ink=Color(0xFF101827)
private val panel=Color(0xFF192438)
private val cyan=Color(0xFF62D6C8)
@Composable private fun QndApp(initialEntities:List<QndItem>,initialTasks:List<QndItem>,saveEntities:(List<QndItem>)->Unit,saveTasks:(List<QndItem>)->Unit) {
    var entities by remember { mutableStateOf(initialEntities) }
    var tasks by remember { mutableStateOf(initialTasks) }
    var tab by remember { mutableStateOf(0) }
    var title by remember { mutableStateOf("") }
    var detail by remember { mutableStateOf("") }
    MaterialTheme(colorScheme=darkColorScheme(primary=cyan,background=ink,surface=panel)) {
        Surface(Modifier.fillMaxSize(),color=ink) {
            Column(Modifier.fillMaxSize().padding(horizontal=20.dp)) {
                Spacer(Modifier.height(28.dp))
                Row(verticalAlignment=Alignment.CenterVertically) {
                    Icon(Icons.Default.Public,null,tint=cyan,modifier=Modifier.size(32.dp))
                    Spacer(Modifier.width(10.dp))
                    Column { Text("QND UNIVERSE",fontSize=20.sp,fontWeight=FontWeight.Black,color=Color.White); Text("YOUR DIGITAL FOUNDATION · 0.1.0",fontSize=10.sp,color=cyan) }
                }
                Spacer(Modifier.height(24.dp))
                Text("مرحبًا بك في كونك",fontSize=25.sp,fontWeight=FontWeight.Bold,color=Color.White)
                Text("نواة محلية تحفظ بياناتك على هذا الجهاز.",color=Color.LightGray,fontSize=13.sp)
                Spacer(Modifier.height(18.dp))
                Row(horizontalArrangement=Arrangement.spacedBy(10.dp)) {
                    StatCard("الكيانات",entities.size.toString(),Modifier.weight(1f))
                    StatCard("المهام المفتوحة",tasks.count{!it.done}.toString(),Modifier.weight(1f))
                    StatCard("المكتمل",tasks.count{it.done}.toString(),Modifier.weight(1f))
                }
                Spacer(Modifier.height(18.dp))
                Row(horizontalArrangement=Arrangement.spacedBy(8.dp)) {
                    FilterChip(selected=tab==0,onClick={tab=0},label={Text("الكيانات")},leadingIcon={Icon(Icons.Default.Public,null)})
                    FilterChip(selected=tab==1,onClick={tab=1},label={Text("المهام")},leadingIcon={Icon(Icons.Default.TaskAlt,null)})
                }
                Spacer(Modifier.height(12.dp))
                Card(colors=CardDefaults.cardColors(containerColor=panel),shape=RoundedCornerShape(18.dp)) {
                    Column(Modifier.padding(14.dp)) {
                        Text(if(tab==0)"إضافة كيان إلى QND" else "تسجيل مهمة جديدة",color=Color.White,fontWeight=FontWeight.Bold)
                        Spacer(Modifier.height(10.dp))
                        OutlinedTextField(value=title,onValueChange={title=it},modifier=Modifier.fillMaxWidth(),singleLine=true,label={Text("الاسم أو العنوان")})
                        Spacer(Modifier.height(8.dp))
                        OutlinedTextField(value=detail,onValueChange={detail=it},modifier=Modifier.fillMaxWidth(),label={Text("وصف مختصر")},minLines=2)
                        Spacer(Modifier.height(10.dp))
                        Button(onClick={
                            if(title.isNotBlank()) {
                                val item=QndItem(UUID.randomUUID().toString(),title.trim(),detail.trim())
                                if(tab==0){entities=entities+item;saveEntities(entities)}else{tasks=tasks+item;saveTasks(tasks)}
                                title="";detail=""
                            }
                        },modifier=Modifier.fillMaxWidth()) { Icon(Icons.Default.Add,null); Spacer(Modifier.width(6.dp)); Text("حفظ في هذا الجهاز") }
                    }
                }
                Spacer(Modifier.height(12.dp))
                Text(if(tab==0)"خريطة الكيانات" else "قائمة التنفيذ",color=Color.White,fontWeight=FontWeight.Bold,fontSize=17.sp)
                val list=if(tab==0)entities else tasks
                LazyColumn(contentPadding=PaddingValues(vertical=8.dp),verticalArrangement=Arrangement.spacedBy(8.dp),modifier=Modifier.weight(1f)) {
                    items(list,key={it.id}) { item ->
                        Card(colors=CardDefaults.cardColors(containerColor=panel),shape=RoundedCornerShape(14.dp)) {
                            Row(Modifier.fillMaxWidth().padding(12.dp),verticalAlignment=Alignment.CenterVertically) {
                                if(tab==1) IconButton(onClick={tasks=tasks.map{if(it.id==item.id)it.copy(done=!it.done)else it};saveTasks(tasks)}) { Icon(Icons.Default.CheckCircle,null,tint=if(item.done)cyan else Color.Gray) }
                                Column(Modifier.weight(1f)) { Text(item.title,color=Color.White,fontWeight=FontWeight.SemiBold); if(item.detail.isNotBlank())Text(item.detail,color=Color.LightGray,fontSize=12.sp); if(item.done)Text("مكتملة",color=cyan,fontSize=11.sp) }
                                IconButton(onClick={if(tab==0){entities=entities.filterNot{it.id==item.id};saveEntities(entities)}else{tasks=tasks.filterNot{it.id==item.id};saveTasks(tasks)}}) { Icon(Icons.Default.Delete,null,tint=Color(0xFFFF8A8A)) }
                            }
                        }
                    }
                    if(list.isEmpty()) item { Text("لا توجد سجلات بعد. أضف أول سجل من النموذج أعلاه.",color=Color.Gray,modifier=Modifier.padding(12.dp)) }
                }
                Text("QND · LOCAL-FIRST · بياناتك محفوظة محليًا",color=Color.Gray,fontSize=10.sp,modifier=Modifier.align(Alignment.CenterHorizontally).padding(bottom=14.dp))
            }
        }
    }
}
@Composable private fun StatCard(label:String,value:String,modifier:Modifier=Modifier) {
    Card(modifier,colors=CardDefaults.cardColors(containerColor=panel),shape=RoundedCornerShape(14.dp)) {
        Column(Modifier.padding(12.dp)) { Text(value,color=cyan,fontSize=24.sp,fontWeight=FontWeight.Bold); Text(label,color=Color.LightGray,fontSize=11.sp) }
    }
}
