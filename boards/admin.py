from django.contrib import admin
from .models import Board, Topic

# Register your models here.
admin.site.site_header = "Discussion Board Admin"
admin.site.site_title = "Discussion Board Admin Portal"
admin.site.index_title = "Welcome to the Discussion Board Admin Portal"

class InlineTopic(admin.TabularInline):
    '''Inline admin interface for topics in a board'''
    model = Topic
    extra = 1
    
@admin.register(Board)
class BoardAdmin(admin.ModelAdmin):
    '''Admin interface for boards'''
    list_display = ('name', 'description')
    search_fields = ('name', 'description')
    list_filter = ('name',) 
    inlines = [InlineTopic]
    
@admin.register(Topic)
class TopicAdmin(admin.ModelAdmin):
    '''Admin interface for topics'''
    fields = ('subject', 'board', 'created_by')
    list_display = ('subject', 'board', 'combine_fields')
    list_display_links = ('subject',)
    list_editable = ('board',)
    list_filter = ('created_by', 'created_at')
    
    def combine_fields(self, obj):
        '''Combine created_by and created_at fields for display in list view'''
        return f"{obj.created_by} - {obj.created_at}"
