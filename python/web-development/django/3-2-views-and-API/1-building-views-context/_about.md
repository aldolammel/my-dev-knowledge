#### Python > Django > Views
# Building the context (Django API)

---

Here `context` is the package of data that a back-end's view sends to the template (front-end).

All Django *views* live in a sub-app's `views.py` file.

Everything from a database that's (or should be) available in a template (front-end), it's because Django likely created a `context` in a `views.py` class or function.

In order to allocate data in a *view*, most of the time you'll set the data in a [dictionary](/python/python-knowledge/dictionary.md) named as `context` (convention).

![](/python/web-development/django/django-dataflow-simplified-by-aldolammel.png)
In the chart above, read "Front-end framework" as *Django Template*. 

---
## Creating View as class (recommended):
In `/apps/a_subapp_folder/views.py`:
```python
class ViewNameExample(View):  # This "View" is a inheritance that you got many options where everyone have a bunch of benefits.

	# code logic here if needed!
	
	def get(self, request):
		'''Exposing a specific data from db.'''
        form = models.Recipe()
        context = {
            'my_form': form,  # In a template, it can be called as {{ my_form }}.
        }
        return render(request, 'recipes/index.html', context) # This would be: /apps/a_subapp_folder/templates/recipes/index.html
```
Full example: [/python/web-development/django/3-2-views-and-API/1-building-views-context/class-based/view-class-basic-usage](/python/web-development/django/3-2-views-and-API/1-building-views-context/class-based/view-class-basic-usage.md)

---
## Creating View as function:
In `/apps/a_subapp_folder/views.py`:
```python
def view_name_example(request):

	# code logic here!

	context = {
		'my_recipes': recipes,  # In a template, it can be called as {{ my_recipes }}.
		'my_restaurants': restaurants,
		'has_error': False,
	}
	return render(request, 'recipes/index.html', context) # This would be: /apps/a_subapp_folder/templates/recipes/index.html
```
Full example: [/python/web-development/django/3-2-views-and-API/1-building-views-context/function-based/view-func-basic-usage.py](/python/web-development/django/3-2-views-and-API/1-building-views-context/function-based/view-func-basic-usage.py)

---
## Always use a `context` var:
Avoid to declare your context dictionary like this:
```python
return render(request, 'template_path_here.html', {'key1': 'value1', 'key2': 'value2'})
```
Instead, declare the context (convention):
```python
context = {
	'key1': 'value1',
	'key2': 'value2',
}
return render(request, 'template_path_here.html', context)
```
You could easily add new vars in the `context` (dictionary) dynamically through your views classes/functions before returning `render()`:
```python
context['key3'] = 'value3'
```

---



