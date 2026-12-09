package com.cineverse.android;

import android.content.Intent;
import android.graphics.Bitmap;
import android.os.SystemClock;
import androidx.test.core.app.ActivityScenario;
import androidx.test.ext.junit.runners.AndroidJUnit4;
import androidx.test.platform.app.InstrumentationRegistry;
import org.junit.Test;
import org.junit.runner.RunWith;
import java.io.File;
import java.io.FileOutputStream;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.atomic.AtomicReference;
import static org.junit.Assert.*;

@RunWith(AndroidJUnit4.class)
public class GalleryTest {
    private String js(ActivityScenario<MainActivity> scenario,String script) throws Exception {
        CountDownLatch done=new CountDownLatch(1);
        AtomicReference<String> result=new AtomicReference<>();
        scenario.onActivity(a->a.workspaceViewForTest().evaluateJavascript(script,value->{result.set(value);done.countDown();}));
        assertTrue("WebView evaluation timed out",done.await(10,TimeUnit.SECONDS));
        return result.get();
    }
    private void await(ActivityScenario<MainActivity> scenario,String script) throws Exception {
        for(int i=0;i<60;i++){if("true".equals(js(scenario,script)))return;SystemClock.sleep(500);}
        fail("Workspace condition failed: "+script);
    }
    @Test public void captureWorkspace() throws Exception {
        var instrumentation=InstrumentationRegistry.getInstrumentation();
        var context=instrumentation.getTargetContext();
        Intent intent=new Intent(context,MainActivity.class).putExtra("test_workspace","http://10.0.2.2:8000/");
        try(ActivityScenario<MainActivity> scenario=ActivityScenario.launch(intent)){
            await(scenario,"document.readyState==='complete' && !!document.querySelector('#universes .tile, #universes > *')");
            File dir=context.getExternalFilesDir("gallery"); assertNotNull(dir); assertTrue(dir.isDirectory()||dir.mkdirs());
            String[][] screens={{"home","01-discover"},{"experiences","02-adventure-lab"},{"create","03-create-studio"},{"library","04-media-vault"},{"projects","05-productions"},{"rooms","06-watch-parties"},{"immersive","07-immersive-cinema"},{"orchestration","08-agent-orchestration"},{"governance","09-trust-operations"}};
            for(String[] screen:screens){
                js(scenario,"document.querySelector('nav [data-tab="+screen[0]+"]').click(); window.scrollTo(0,0); true");
                await(scenario,"!document.getElementById('"+screen[0]+"').classList.contains('hidden')");
                instrumentation.waitForIdleSync(); SystemClock.sleep(1000);
                Bitmap bitmap=instrumentation.getUiAutomation().takeScreenshot(); assertNotNull(bitmap);
                try(FileOutputStream out=new FileOutputStream(new File(dir,screen[1]+".png"))){assertTrue(bitmap.compress(Bitmap.CompressFormat.PNG,100,out));}
                finally{bitmap.recycle();}
            }
        }
    }
}
