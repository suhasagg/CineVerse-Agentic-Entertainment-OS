package com.cineverse.android;

import android.app.Activity;
import android.app.AlertDialog;
import android.content.Intent;
import android.content.SharedPreferences;
import android.graphics.Color;
import android.os.Bundle;
import android.view.View;
import android.widget.*;
import android.text.Editable;
import android.text.TextWatcher;
import android.view.WindowInsets;
import java.util.ArrayList;
import java.util.Locale;

/** Native task-specific preparation screens. No external action is executed here. */
public final class ScreenCatalogActivity extends Activity {
    static final String[][] SCREENS = {
        {"1","Discover cinema","home","Find a creative universe","Genre","Mood","Viewing format"},
        {"2","Community premieres","home","Discover productions to watch together","Theme","Audience","Watch date"},
        {"3","Adventure lab","experiences","Prepare an original adventure","World","Mission","Hero"},
        {"4","Hollywood adventure","experiences","Develop an original or authorized action adventure","Setting","Character","Plot twist"},
        {"5","Dream wrestling","experiences","Plan a fictional wrestling storyline","Competitors (original or authorized)","Match rules","Story arc"},
        {"6","Animation world","experiences","Develop an animated story concept","Visual style","Character","World"},
        {"7","Nostalgia cinema","experiences","Reimagine a cinematic era","Era","Theme","Original story"},
        {"8","Game-inspired cinema","experiences","Prepare a cinematic quest","World","Objective","Obstacle"},
        {"9","Alternate endings","experiences","Explore a different story outcome","Original or authorized premise","Turning point","New ending"},
        {"10","Memory stories","experiences","Shape a private memory into a narrative","Setting","Mood","Story outline"},
        {"11","Create studio","create","Prepare a new production brief","Title","Story","Creative direction"},
        {"12","Cast and self-insert","create","Plan character roles with appropriate consent","Character","Role","Reference notes"},
        {"13","World building","create","Define a consistent fictional world","World name","Rules","Locations"},
        {"14","Screenplay","create","Draft a screenplay outline","Opening","Conflict","Resolution"},
        {"15","Shot planning","create","Plan a cinematic sequence","Scene","Camera direction","Duration"},
        {"16","Visual direction","create","Define a look for your production","Style","Color palette","Lighting"},
        {"17","Media vault","library","Organize a media import plan","Asset name","Media type","Rights notes"},
        {"18","Reference boards","library","Prepare an authorized reference collection","Collection title","Theme","Source notes"},
        {"19","Media timeline","projects","Outline the order of production clips","Project","Clip order","Trim notes"},
        {"20","Production review","projects","Prepare feedback for a project revision","Project","Revision","Review notes"},
        {"21","Story revisions","projects","Outline changes to an existing story","Project","Change request","Acceptance criteria"},
        {"22","Render planning","projects","Prepare a rendering request for human review","Project","Target duration","Cost limit"},
        {"23","Publishing review","projects","Prepare distribution review without posting","Project","Intended audience","Rights checklist"},
        {"24","Watch parties","rooms","Prepare a shared premiere","Production","Room name","Preferred time"},
        {"25","Room chat","rooms","Prepare discussion topics for a watch party","Room","Discussion prompt","House rules"},
        {"26","Immersive cinema","immersive","Prepare a fullscreen or compatible theatre session","Movie","Viewing format","Accessibility needs"},
        {"27","Agent graph explorer","orchestration","Prepare a graph inspection","Project","Agent role","Question"},
        {"28","Human checkpoint review","orchestration","Prepare a checklist for a production gate","Project","Checkpoint","Review criteria"},
        {"29","Rights and consent","governance","Prepare a rights review before production","Asset","Permission status","Evidence notes"},
        {"30","Trust and operations","governance","Prepare an operational investigation","Project or run","Issue","Expected behavior"}
    };
    private final int ink=Color.parseColor("#F2EDFF"), bg=Color.parseColor("#10111F"), accent=Color.parseColor("#7861D1");
    private LinearLayout body;
    private ScrollView scroll;
    private SharedPreferences drafts;
    private int current=-1;
    private TextView title;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        drafts=getSharedPreferences("native_task_drafts",MODE_PRIVATE);
        scroll=new ScrollView(this);
        scroll.setFillViewport(true);
        body=new LinearLayout(this); body.setOrientation(LinearLayout.VERTICAL);
        body.setBackgroundColor(bg); scroll.setBackgroundColor(bg);
        scroll.addView(body,new ScrollView.LayoutParams(-1,-2));
        setContentView(scroll);
        scroll.setOnApplyWindowInsetsListener((v,insets)->{
            if(android.os.Build.VERSION.SDK_INT>=30){
                android.graphics.Insets bars=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout());
                v.setPadding(bars.left,bars.top,bars.right,bars.bottom);
            }else v.setPadding(insets.getSystemWindowInsetLeft(),insets.getSystemWindowInsetTop(),insets.getSystemWindowInsetRight(),insets.getSystemWindowInsetBottom());
            return insets;
        });
        if(state!=null && state.getInt("screen",-1)>=0 && state.getInt("screen",-1)<SCREENS.length)showScreen(state.getInt("screen"));else showCatalog();
    }
    @Override protected void onSaveInstanceState(Bundle out){super.onSaveInstanceState(out);out.putInt("screen",current);}
    private int dp(int n){return Math.round(n*getResources().getDisplayMetrics().density);}
    private TextView text(String s,int size,boolean bold){
        TextView t=new TextView(this);t.setText(s);t.setTextColor(ink);t.setTextSize(size);t.setPadding(0,dp(6),0,dp(8));
        if(bold)t.setTypeface(null,android.graphics.Typeface.BOLD);return t;
    }
    private Button button(String label,Runnable action){
        Button b=new Button(this);b.setText(label);b.setAllCaps(false);b.setTextColor(Color.WHITE);b.setBackgroundTintList(android.content.res.ColorStateList.valueOf(accent));
        b.setMinHeight(dp(48));b.setOnClickListener(v->action.run());return b;
    }
    private void reset(){body.removeAllViews();body.setPadding(dp(20),dp(16),dp(20),dp(24));scroll.post(()->scroll.scrollTo(0,0));}
    void showCatalog(){
        current=-1;reset();body.addView(text("CINEVERSE  /  MOBILE WORKSPACE",12,true));
        body.addView(text("Choose your next task",30,true));body.addView(text("30 native screens · private device drafts · connected workspace",15,false));
        EditText search=new EditText(this);search.setSingleLine();search.setTextColor(ink);search.setHintTextColor(ink);search.setHint("Search screens");body.addView(search);
        LinearLayout list=new LinearLayout(this);list.setOrientation(LinearLayout.VERTICAL);body.addView(list);
        Runnable populate=()->{
            list.removeAllViews();String q=search.getText().toString().trim().toLowerCase(Locale.ROOT);
            for(int i=0;i<SCREENS.length;i++){final int index=i;String[] s=SCREENS[i];
                if(!(s[1]+" "+s[3]).toLowerCase(Locale.ROOT).contains(q))continue;
                list.addView(button(String.format(Locale.ROOT,"%02d  ·  %s",i+1,s[1]),()->showScreen(index)));
            }
            if(list.getChildCount()==0)list.addView(text("No matching screens.",16,false));
        };
        search.addTextChangedListener(new TextWatcher(){public void beforeTextChanged(CharSequence s,int start,int count,int after){}public void onTextChanged(CharSequence s,int start,int before,int count){populate.run();}public void afterTextChanged(Editable e){}});
        populate.run();body.addView(button("Back to workspace",()->finish()));
    }
    void showScreen(int index){
        if(index<0||index>=SCREENS.length)throw new IllegalArgumentException("Unknown screen");
        current=index;reset();String[] s=SCREENS[index];
        body.addView(button("‹ All screens",this::showCatalog));
        body.addView(text(String.format(Locale.ROOT,"WORKSPACE  /  %02d OF %02d",index+1,SCREENS.length),12,true));
        title=text(s[1],29,true);body.addView(title);body.addView(text(s[3],17,false));
        body.addView(text("Preparation draft — no live data or external actions. Only save non-sensitive information on this device.",13,false));
        ArrayList<EditText> fields=new ArrayList<>();
        for(int j=4;j<s.length;j++){final String key=s[0]+"."+j;
            TextView label=text(s[j],15,true);body.addView(label);
            EditText field=new EditText(this);field.setTextColor(ink);field.setHintTextColor(ink);
            field.setHint("Enter "+s[j].toLowerCase(Locale.ROOT));field.setContentDescription(s[j]);field.setMinLines(1);field.setMaxLines(4);
            field.setInputType(android.text.InputType.TYPE_CLASS_TEXT|android.text.InputType.TYPE_TEXT_FLAG_MULTI_LINE|android.text.InputType.TYPE_TEXT_FLAG_CAP_SENTENCES);
            field.setFilters(new android.text.InputFilter[]{new android.text.InputFilter.LengthFilter(1500)});field.setText(drafts.getString(key,""));body.addView(field);fields.add(field);
        }
        TextView status=text("",14,false);body.addView(status);
        body.addView(button("Save private draft",()->{SharedPreferences.Editor edit=drafts.edit();for(int i=0;i<fields.size();i++)edit.putString(s[0]+"."+(i+4),fields.get(i).getText().toString());edit.apply();status.setText("Draft saved on this device. Not sent to the workspace.");}));
        body.addView(button("Clear draft",()->new AlertDialog.Builder(this).setTitle("Clear this draft?").setNegativeButton("Cancel",null).setPositiveButton("Clear",(d,w)->{
            SharedPreferences.Editor edit=drafts.edit();for(int i=0;i<fields.size();i++){edit.remove(s[0]+"."+(i+4));fields.get(i).setText("");}edit.apply();status.setText("Draft cleared.");
        }).show()));
        body.addView(button("Open connected workspace",()->{setResult(RESULT_OK,new Intent().putExtra("workspace_section",s[2]));finish();}));
        body.addView(text("Drafts are not automatically transferred. Complete the task and any required approvals in the original workspace.",13,false));
        LinearLayout nav=new LinearLayout(this);if(index>0)nav.addView(button("Previous",()->showScreen(index-1)),new LinearLayout.LayoutParams(0,-2,1));if(index+1<SCREENS.length)nav.addView(button("Next",()->showScreen(index+1)),new LinearLayout.LayoutParams(0,-2,1));body.addView(nav);
    }
    String titleForTest(){return title==null?"":title.getText().toString();}
    @Override public void onBackPressed(){if(current>=0)showCatalog();else super.onBackPressed();}
}
